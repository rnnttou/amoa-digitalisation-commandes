#!/usr/bin/env python3
"""Génère les artefacts du projet AtlasBoissons à partir d'une source unique :
  - bpmn/as-is.bpmn, bpmn/to-be.bpmn   (BPMN 2.0 avec diagramme DI, ouvrables dans Camunda Modeler)
  - bpmn/img/as-is.svg, to-be.svg      (export image des mêmes schémas)
  - backlog/user-stories.md            (backlog lisible, groupé par épic)
  - backlog/jira-import.csv            (import CSV Jira : épics + stories)

Usage : py tools/generate.py   (Python 3, bibliothèque standard uniquement)
"""
import csv
import textwrap
from collections import Counter
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

ROOT = Path(__file__).resolve().parent.parent

# --------------------------------------------------------------------------
# 1. BPMN : mise en page commune au .bpmn et au .svg
# --------------------------------------------------------------------------
LANE_H, LANE_X, X0, PITCH = 200, 30, 160, 170
SIZES = {"event": (36, 36), "gateway": (50, 50), "task": (140, 80)}
KIND = {"startEvent": "event", "endEvent": "event", "exclusiveGateway": "gateway",
        "task": "task", "userTask": "task", "serviceTask": "task", "manualTask": "task"}
ANN_W, ANN_H = 150, 46


def N(nid, typ, name, lane, col, doc=None, dy=0):
    return dict(id=nid, typ=typ, name=name, lane=lane, col=col, doc=doc, dy=dy)


def layout(lanes, nodes, edges, annots):
    by_id = {n["id"]: n for n in nodes}
    box = {}
    for n in nodes:
        w, h = SIZES[KIND[n["typ"]]]
        cx, cy = X0 + n["col"] * PITCH, n["lane"] * LANE_H + LANE_H // 2 + n["dy"]
        box[n["id"]] = dict(cx=cx, cy=cy, w=w, h=h, lane=n["lane"], col=n["col"])
    width = X0 + max(n["col"] for n in nodes) * PITCH + 120
    height = len(lanes) * LANE_H

    routes = []
    for src, tgt, label in edges:
        s, t = box[src], box[tgt]
        scx, scy, sw, sh, sl, sc = s["cx"], s["cy"], s["w"], s["h"], s["lane"], s["col"]
        tcx, tcy, tw, th, tl, tc = t["cx"], t["cy"], t["w"], t["h"], t["lane"], t["col"]
        if sc == tc:
            down = tcy > scy
            pts = [(scx, scy + (sh // 2 if down else -sh // 2)), (tcx, tcy + (-th // 2 if down else th // 2))]
        elif sc < tc and sl == tl:
            if scy == tcy:
                pts = [(scx + sw // 2, scy), (tcx - tw // 2, tcy)]
            else:
                pts = [(scx, scy + (sh // 2 if tcy > scy else -sh // 2)), (scx, tcy), (tcx - tw // 2, tcy)]
        elif sc < tc:
            pts = [(scx + sw // 2, scy), (tcx, scy), (tcx, tcy + (-th // 2 if tl > sl else th // 2))]
        elif sl == tl:  # boucle de retour dans la même lane
            yb = sl * LANE_H + LANE_H - 12
            off = 25 if sw == 140 else 0
            pts = [(scx + off, scy + sh // 2), (scx + off, yb), (tcx, yb), (tcx, tcy + th // 2)]
        else:
            pts = [(scx, scy + (sh // 2 if tl > sl else -sh // 2)), (scx, tcy), (tcx + tw // 2, tcy)]
        routes.append((src, tgt, label, pts))

    ann_boxes = []
    for aid, tid, text, pos in annots:
        t = box[tid]
        x = t["cx"] + 6
        y = t["lane"] * LANE_H + 6 if pos == "above" else t["cy"] + t["h"] // 2 + 8
        if pos == "above":
            apts = [(t["cx"] + 30, y + ANN_H), (t["cx"] + 30, t["cy"] - t["h"] // 2)]
        else:
            apts = [(t["cx"] + 30, t["cy"] + t["h"] // 2), (t["cx"] + 30, y)]
        ann_boxes.append(dict(id=aid, task=tid, text=text, x=x, y=y, pts=apts))
    return box, routes, ann_boxes, width, height


def build_bpmn(pid, title, lanes, nodes, edges, annots):
    box, routes, anns, width, height = layout(lanes, nodes, edges, annots)
    o = ['<?xml version="1.0" encoding="UTF-8"?>',
         '<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL" '
         'xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI" '
         'xmlns:dc="http://www.omg.org/spec/DD/20100524/DC" '
         'xmlns:di="http://www.omg.org/spec/DD/20100524/DI" '
         f'id="Defs_{pid}" targetNamespace="http://atlasboissons.example/bpmn">',
         f'  <bpmn:collaboration id="Collab_{pid}">',
         f'    <bpmn:participant id="Part_{pid}" name={quoteattr(title)} processRef="Process_{pid}" />',
         '  </bpmn:collaboration>',
         f'  <bpmn:process id="Process_{pid}" isExecutable="false">',
         '    <bpmn:laneSet id="LaneSet_1">']
    for i, lname in enumerate(lanes):
        o.append(f'      <bpmn:lane id="Lane_{i}" name={quoteattr(lname)}>')
        o += [f'        <bpmn:flowNodeRef>{n["id"]}</bpmn:flowNodeRef>' for n in nodes if n["lane"] == i]
        o.append('      </bpmn:lane>')
    o.append('    </bpmn:laneSet>')
    for n in nodes:
        if n["doc"]:
            o += [f'    <bpmn:{n["typ"]} id="{n["id"]}" name={quoteattr(n["name"])}>',
                  f'      <bpmn:documentation>{escape(n["doc"])}</bpmn:documentation>',
                  f'    </bpmn:{n["typ"]}>']
        else:
            o.append(f'    <bpmn:{n["typ"]} id="{n["id"]}" name={quoteattr(n["name"])} />')
    for src, tgt, label, _ in routes:
        lab = f' name={quoteattr(label)}' if label else ''
        o.append(f'    <bpmn:sequenceFlow id="Flow_{src}_{tgt}"{lab} sourceRef="{src}" targetRef="{tgt}" />')
    for a in anns:
        o += [f'    <bpmn:textAnnotation id="{a["id"]}"><bpmn:text>{escape(a["text"])}</bpmn:text></bpmn:textAnnotation>',
              f'    <bpmn:association id="Assoc_{a["id"]}" sourceRef="{a["task"]}" targetRef="{a["id"]}" />']
    o.append('  </bpmn:process>')
    o += ['  <bpmndi:BPMNDiagram id="Diagram_1">',
          f'    <bpmndi:BPMNPlane id="Plane_1" bpmnElement="Collab_{pid}">',
          f'      <bpmndi:BPMNShape id="Part_{pid}_di" bpmnElement="Part_{pid}" isHorizontal="true">',
          f'        <dc:Bounds x="0" y="0" width="{width}" height="{height}" />', '      </bpmndi:BPMNShape>']
    for i in range(len(lanes)):
        o += [f'      <bpmndi:BPMNShape id="Lane_{i}_di" bpmnElement="Lane_{i}" isHorizontal="true">',
              f'        <dc:Bounds x="{LANE_X}" y="{i * LANE_H}" width="{width - LANE_X}" height="{LANE_H}" />',
              '      </bpmndi:BPMNShape>']
    for n in nodes:
        b = box[n["id"]]
        extra = ' isMarkerVisible="true"' if n["typ"] == "exclusiveGateway" else ''
        o += [f'      <bpmndi:BPMNShape id="{n["id"]}_di" bpmnElement="{n["id"]}"{extra}>',
              f'        <dc:Bounds x="{b["cx"] - b["w"] // 2}" y="{b["cy"] - b["h"] // 2}" width="{b["w"]}" height="{b["h"]}" />',
              '      </bpmndi:BPMNShape>']
    for a in anns:
        o += [f'      <bpmndi:BPMNShape id="{a["id"]}_di" bpmnElement="{a["id"]}">',
              f'        <dc:Bounds x="{a["x"]}" y="{a["y"]}" width="{ANN_W}" height="{ANN_H}" />',
              '      </bpmndi:BPMNShape>']
    for src, tgt, _, pts in routes:
        o.append(f'      <bpmndi:BPMNEdge id="Flow_{src}_{tgt}_di" bpmnElement="Flow_{src}_{tgt}">')
        o += [f'        <di:waypoint x="{x}" y="{y}" />' for x, y in pts]
        o.append('      </bpmndi:BPMNEdge>')
    for a in anns:
        o.append(f'      <bpmndi:BPMNEdge id="Assoc_{a["id"]}_di" bpmnElement="Assoc_{a["id"]}">')
        o += [f'        <di:waypoint x="{x}" y="{y}" />' for x, y in a["pts"]]
        o.append('      </bpmndi:BPMNEdge>')
    o += ['    </bpmndi:BPMNPlane>', '  </bpmndi:BPMNDiagram>', '</bpmn:definitions>', '']
    return "\n".join(o)


def build_svg(title, lanes, nodes, edges, annots):
    box, routes, anns, width, height = layout(lanes, nodes, edges, annots)
    top = 40
    W, H = width + 20, height + top + 10
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
         'font-family="Arial, Helvetica, sans-serif" font-size="12">',
         '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" '
         'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#222"/></marker></defs>',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         f'<text x="10" y="26" font-size="16" font-weight="bold">{escape(title)}</text>',
         f'<g transform="translate(10,{top})">',
         f'<rect x="0" y="0" width="{width}" height="{height}" fill="none" stroke="#222" stroke-width="1.5"/>']
    for i, lname in enumerate(lanes):
        y = i * LANE_H
        fill = "#f7f9fc" if i % 2 == 0 else "#ffffff"
        o += [f'<rect x="{LANE_X}" y="{y}" width="{width - LANE_X}" height="{LANE_H}" fill="{fill}" stroke="#222"/>',
              f'<rect x="0" y="{y}" width="{LANE_X}" height="{LANE_H}" fill="#e8edf5" stroke="#222"/>',
              f'<text transform="translate(19,{y + LANE_H / 2}) rotate(-90)" text-anchor="middle" '
              f'font-weight="bold">{escape(lname)}</text>']

    def lines(text, width_chars, x, y, anchor="middle", lh=14, size=None):
        ls = textwrap.wrap(text, width_chars) or [""]
        y0 = y - (len(ls) - 1) * lh / 2
        sz = f' font-size="{size}"' if size else ''
        return "".join(f'<text x="{x}" y="{y0 + k * lh + 4}" text-anchor="{anchor}"{sz}>{escape(l)}</text>'
                       for k, l in enumerate(ls))

    for src, tgt, label, pts in routes:
        d = " ".join(f"{x},{y}" for x, y in pts)
        o.append(f'<polyline points="{d}" fill="none" stroke="#222" stroke-width="1.5" marker-end="url(#ar)"/>')
        if label:
            (x1, y1), (x2, y2) = pts[0], pts[1]
            if abs(x2 - x1) >= abs(y2 - y1):
                o.append(f'<text x="{x1 + 6}" y="{y1 - 6}" font-size="11" font-style="italic">{escape(label)}</text>')
            else:
                o.append(f'<text x="{x1 + 6}" y="{y1 + (16 if y2 > y1 else -8)}" font-size="11" '
                         f'font-style="italic">{escape(label)}</text>')
    for n in nodes:
        b = box[n["id"]]
        cx, cy, w, h = b["cx"], b["cy"], b["w"], b["h"]
        k = KIND[n["typ"]]
        if k == "task":
            o.append(f'<rect x="{cx - w // 2}" y="{cy - h // 2}" width="{w}" height="{h}" rx="10" '
                     'fill="#fff" stroke="#222" stroke-width="1.5"/>')
            o.append(lines(n["name"], 20, cx, cy))
        elif k == "event":
            sw = 4 if n["typ"] == "endEvent" else 1.5
            o.append(f'<circle cx="{cx}" cy="{cy}" r="18" fill="#fff" stroke="#222" stroke-width="{sw}"/>')
            o.append(lines(n["name"], 16, cx, cy + 40, size=11))
        else:
            o.append(f'<polygon points="{cx},{cy - 25} {cx + 25},{cy} {cx},{cy + 25} {cx - 25},{cy}" '
                     'fill="#fff" stroke="#222" stroke-width="1.5"/>')
            o.append(f'<path d="M{cx - 8} {cy - 8}L{cx + 8} {cy + 8}M{cx + 8} {cy - 8}L{cx - 8} {cy + 8}" '
                     'stroke="#222" stroke-width="2.5"/>')
            o.append(lines(n["name"], 22, cx, cy - 42, size=11))
    for a in anns:
        d = " ".join(f"{x},{y}" for x, y in a["pts"])
        o.append(f'<polyline points="{d}" fill="none" stroke="#c0392b" stroke-width="1.2" stroke-dasharray="4 3"/>')
        o.append(f'<rect x="{a["x"]}" y="{a["y"]}" width="{ANN_W}" height="{ANN_H}" fill="#fdecea" '
                 'stroke="#c0392b" stroke-width="1.2"/>')
        o.append(lines(a["text"], 27, a["x"] + 5, a["y"] + ANN_H / 2, anchor="start", lh=12, size=10))
    o += ['</g>', '</svg>', '']
    return "\n".join(o)


# --- AS-IS : 4 couloirs ---------------------------------------------------
AS_IS_LANES = ["Client", "Commercial", "Magasinier", "Comptable"]
AS_IS_NODES = [
    N("s", "startEvent", "Commande reçue", 0, 0),
    N("t1", "task", "Passer la commande par téléphone ou WhatsApp", 0, 1),
    N("t2", "manualTask", "Noter la commande dans Excel", 1, 2,
      "IRRITANT : saisie manuelle dans Excel, risque d'erreur de quantité, aucune visibilité partagée."),
    N("t3", "manualTask", "Envoyer le fichier au magasin", 1, 3),
    N("t4", "manualTask", "Vérifier le stock à la main", 2, 4,
      "IRRITANT : vérification manuelle, lente ; les ruptures sont découvertes trop tard."),
    N("g1", "exclusiveGateway", "Stock suffisant ?", 2, 5),
    N("t5", "manualTask", "Prévenir le commercial", 2, 6, dy=55),
    N("t6", "manualTask", "Rappeler le client", 1, 9,
      "IRRITANT : rappel du client, temps perdu et livraison retardée."),
    N("t7", "manualTask", "Préparer et livrer la commande", 2, 7),
    N("t8", "manualTask", "Ressaisir la commande", 3, 8,
      "IRRITANT : RESSAISIE de la commande par la comptabilité, source d'erreurs."),
    N("t9", "manualTask", "Établir la facture dans Word ou Excel", 3, 9,
      "IRRITANT : facture faite à la main, donc en retard."),
    N("t10", "manualTask", "Envoyer la facture", 3, 10),
    N("e", "endEvent", "Facture envoyée", 3, 11),
]
AS_IS_EDGES = [
    ("s", "t1", ""), ("t1", "t2", ""), ("t2", "t3", ""), ("t3", "t4", ""), ("t4", "g1", ""),
    ("g1", "t7", "Oui"), ("g1", "t5", "Non"), ("t5", "t6", ""), ("t6", "t2", "Commande ajustée"),
    ("t7", "t8", ""), ("t8", "t9", ""), ("t9", "t10", ""), ("t10", "e", ""),
]
AS_IS_ANNOTS = [
    ("Ann_t2", "t2", "Irritant : saisie manuelle dans Excel", "above"),
    ("Ann_t4", "t4", "Irritant : vérification manuelle du stock, ruptures découvertes trop tard", "below"),
    ("Ann_t6", "t6", "Irritant : rappel du client, temps perdu", "above"),
    ("Ann_t8", "t8", "Irritant : ressaisie de la commande", "above"),
    ("Ann_t9", "t9", "Irritant : facture tardive, faite à la main", "above"),
]

# --- TO-BE : 5 couloirs (ajout ERP) --------------------------------------
TO_BE_LANES = ["Client", "Commercial", "ERP", "Magasinier", "Comptable"]
TO_BE_NODES = [
    N("s", "startEvent", "Commande reçue", 0, 0),
    N("a1", "task", "Passer la commande", 0, 1),
    N("a2", "userTask", "Saisir la commande une seule fois dans l'ERP", 1, 2,
      "GAIN : saisie unique, plus de ressaisie (BF01)."),
    N("a3", "serviceTask", "Vérifier le stock en temps réel", 2, 3,
      "GAIN : contrôle automatique et immédiat (BF02)."),
    N("g1", "exclusiveGateway", "Stock suffisant ?", 2, 4),
    N("a4", "serviceTask", "Alerter le commercial", 2, 5,
      "GAIN : rupture détectée tout de suite (BF03).", dy=55),
    N("a5", "userTask", "Contacter le client et ajuster la commande", 1, 5),
    N("a6", "serviceTask", "Créer le bon de livraison", 2, 6, "GAIN : bon généré automatiquement (BF04)."),
    N("a7", "userTask", "Préparer et valider la livraison dans l'ERP", 3, 7,
      "GAIN : la validation déclenche la mise à jour du stock et la facture (BF05)."),
    N("a8", "serviceTask", "Mettre à jour le stock", 2, 8),
    N("a9", "serviceTask", "Générer la facture", 2, 9, "GAIN : facture automatique après livraison (BF06)."),
    N("a10", "userTask", "Contrôler et envoyer la facture", 4, 10),
    N("e", "endEvent", "Facture envoyée", 4, 11),
]
TO_BE_EDGES = [
    ("s", "a1", ""), ("a1", "a2", ""), ("a2", "a3", ""), ("a3", "g1", ""),
    ("g1", "a6", "Oui"), ("g1", "a4", "Non"), ("a4", "a5", ""), ("a5", "a2", "Commande ajustée"),
    ("a6", "a7", ""), ("a7", "a8", ""), ("a8", "a9", ""), ("a9", "a10", ""), ("a10", "e", ""),
]

# --------------------------------------------------------------------------
# 2. Backlog : épics, 16 user stories, MoSCoW
# --------------------------------------------------------------------------
EPICS = {
    "E1": ("Gestion des commandes", "Saisie, modification, validation et suivi des commandes clients."),
    "E2": ("Livraison et stock", "Stock en temps réel, alertes, bon de livraison et validation de livraison."),
    "E3": ("Facturation et suivi", "Facture automatique, contrôle comptable, notifications et tableau de bord."),
}
# (id, épic, titre, BF, rôle, je veux, afin de, [(critère)], moscow, points)
STORIES = [
    (1, "E1", "Saisir une commande", "BF01", "commercial",
     "saisir la commande d'un client dans l'ERP", "ne plus la ressaisir ailleurs",
     ["Étant donné un client existant, quand je sélectionne des articles et des quantités puis valide, alors la commande est enregistrée avec un numéro unique.",
      "Étant donné un article en stock insuffisant, quand je l'ajoute, alors un message d'alerte s'affiche."], "Must", 5),
    (2, "E1", "Modifier ou annuler une commande", "BF01", "commercial",
     "modifier ou annuler une commande tant qu'elle n'est pas en préparation", "corriger une erreur sans repasser par Excel",
     ["Étant donné une commande au statut « Enregistrée », quand je change une quantité, alors le total et la vérification de stock sont recalculés.",
      "Étant donné une commande « En préparation », quand je tente de la modifier, alors le système refuse et affiche le motif."], "Should", 3),
    (3, "E1", "Consulter la fiche et l'historique d'un client", "BF01", "commercial",
     "voir la fiche d'un client et ses dernières commandes", "reprendre rapidement une commande habituelle",
     ["Étant donné un client sélectionné, quand j'ouvre sa fiche, alors je vois ses coordonnées et ses 20 dernières commandes.",
      "Étant donné une ancienne commande, quand je clique sur « Dupliquer », alors un nouveau brouillon est créé avec les mêmes lignes."], "Could", 3),
    (4, "E1", "Valider les commandes importantes", "RG3", "responsable",
     "valider les commandes dépassant un montant seuil", "maîtriser les risques commerciaux et financiers",
     ["Étant donné une commande supérieure au seuil défini, quand le commercial valide la saisie, alors elle passe en « À valider » et le responsable est notifié.",
      "Étant donné une commande « À valider », quand le responsable l'approuve ou la refuse avec un motif, alors le statut est mis à jour et le commercial est informé."], "Should", 5),
    (5, "E2", "Consulter le stock disponible", "BF02", "commercial",
     "consulter le stock disponible par article en temps réel", "promettre au client des quantités réellement livrables",
     ["Étant donné un article, quand je le recherche par nom ou référence, alors la quantité disponible (stock moins réservations) s'affiche.",
      "Étant donné une livraison validée, quand j'actualise l'écran, alors le stock reflète la sortie en moins de 1 minute."], "Must", 3),
    (6, "E2", "Alerter en cas de stock insuffisant", "BF03", "commercial",
     "être alerté dès qu'un article demandé dépasse le stock disponible", "prévenir le client avant la livraison",
     ["Étant donné une quantité supérieure au stock, quand je valide la ligne, alors une alerte indique la quantité disponible.",
      "Étant donné une alerte affichée, quand je choisis de réduire la quantité ou d'accepter un reliquat, alors la commande est enregistrée avec ce choix."], "Must", 3),
    (7, "E2", "Proposer une alternative en cas de rupture", "BF03", "commercial",
     "voir des articles de substitution quand un produit est en rupture", "sauver la vente",
     ["Étant donné un article en rupture, quand l'alerte s'affiche, alors le système propose les articles de même catégorie en stock.",
      "Étant donné une alternative choisie, quand je la valide, alors la ligne est remplacée et le prix est recalculé."], "Should", 5),
    (8, "E2", "Générer le bon de livraison", "BF04", "magasinier",
     "recevoir automatiquement un bon de livraison pour chaque commande confirmée", "préparer la commande sans fichier Excel",
     ["Étant donné une commande confirmée avec stock suffisant, quand elle est enregistrée, alors un bon de livraison numéroté est créé.",
      "Étant donné un bon de livraison, quand je l'imprime ou l'affiche sur tablette, alors il liste articles, quantités, client et adresse."], "Must", 5),
    (9, "E2", "Valider la livraison", "BF05", "magasinier",
     "valider la livraison dans l'ERP après préparation", "mettre à jour le stock et déclencher la facturation",
     ["Étant donné un bon de livraison préparé, quand je valide la livraison, alors le statut passe à « Livrée » et le stock est décrémenté.",
      "Étant donné une livraison validée, quand le système la traite, alors la facture est générée sans nouvelle saisie."], "Must", 5),
    (10, "E2", "Enregistrer un écart de livraison", "BF05", "magasinier",
     "saisir les quantités réellement livrées en cas d'écart", "facturer ce qui a vraiment été livré",
     ["Étant donné une livraison partielle, quand je saisis la quantité réelle, alors le reliquat reste ouvert et le stock est ajusté.",
      "Étant donné un écart saisi, quand la facture est générée, alors elle porte uniquement les quantités livrées."], "Should", 3),
    (11, "E3", "Générer la facture automatiquement", "BF06", "comptable",
     "obtenir une facture générée automatiquement après la livraison", "supprimer la ressaisie et accélérer la facturation",
     ["Étant donné une livraison validée, quand la facture est créée, alors elle reprend client, articles, quantités livrées, prix et TVA de la commande.",
      "Étant donné une commande non livrée, quand je tente de la facturer, alors le système refuse (règle RG2)."], "Must", 5),
    (12, "E3", "Contrôler et envoyer la facture", "BF06", "comptable",
     "contrôler la facture générée puis l'envoyer au client depuis l'ERP", "garantir l'exactitude avant envoi",
     ["Étant donné une facture générée, quand je l'ouvre, alors je peux la corriger ou la valider avant envoi.",
      "Étant donné une facture validée, quand je l'envoie, alors le client la reçoit par e-mail en PDF et le statut devient « Envoyée »."], "Must", 3),
    (13, "E3", "Suivre l'état d'une commande", "BF07", "commercial",
     "voir à tout moment l'état d'une commande (enregistrée, en préparation, livrée, facturée)", "renseigner le client sans appeler le magasin",
     ["Étant donné une commande, quand j'ouvre son détail, alors son statut et l'historique daté des changements s'affichent.",
      "Étant donné une liste de commandes, quand je filtre par statut ou par client, alors seules les commandes correspondantes apparaissent."], "Must", 3),
    (14, "E3", "Notifier le client de l'avancement", "BF07", "client",
     "être prévenu quand ma commande est confirmée, livrée et facturée", "ne plus avoir à relancer le commercial",
     ["Étant donné une commande qui change de statut, quand le statut est « Confirmée », « Livrée » ou « Facturée », alors le client reçoit un message WhatsApp ou e-mail.",
      "Étant donné un client sans contact renseigné, quand le statut change, alors aucune erreur n'est levée et l'événement est tracé."], "Could", 5),
    (15, "E3", "Consulter le tableau de bord des ventes", "BF08", "responsable",
     "consulter un tableau de bord des ventes, des erreurs et des ruptures", "piloter l'activité et mesurer les gains du projet",
     ["Étant donné une période choisie, quand j'ouvre le tableau de bord, alors je vois chiffre d'affaires, nombre de commandes et top clients.",
      "Étant donné le même écran, quand je le consulte, alors j'y trouve le délai commande → livraison, le délai livraison → facture et le nombre de ruptures."], "Should", 5),
    (16, "E1", "Passer commande en ligne (portail client)", "Hors BF", "client",
     "commander moi-même depuis un portail web", "commander à toute heure sans appeler",
     ["Exclu de la première version : à réévaluer après la phase 2, selon l'adoption de l'ERP par les commerciaux."], "Won't", 8),
]
PRIORITY = {"Must": "Highest", "Should": "High", "Could": "Medium", "Won't": "Low"}
RELEASE = {"Must": "MVP", "Should": "Release-2", "Could": "Release-3", "Won't": "Hors-perimetre"}
LABEL = {"Must": "Must", "Should": "Should", "Could": "Could", "Won't": "Wont"}  # Jira : pas d'apostrophe


def story_description(s):
    sid, ep, title, bf, role, want, why, acs, moscow, pts = s
    lines = [f"En tant que {role}, je veux {want} afin de {why}.", "", f"Besoin couvert : {bf}", "",
             "Critères d'acceptation :"]
    lines += [f"* Critère {i} : {a}" for i, a in enumerate(acs, 1)]
    return "\n".join(lines)


def write_backlog():
    c, pts = Counter(), Counter()
    for s in STORIES:
        c[s[8]] += 1
        pts[s[8]] += s[9]
    o = ["# Backlog produit — AtlasBoissons (16 user stories, MoSCoW)", "",
         "> Fichier généré par `tools/generate.py`. Pour modifier une story, éditer la source puis relancer le script.", "",
         "## Synthèse de priorisation", "", "| MoSCoW (label Jira) | Stories | Points | Release |", "|---|---|---|---|"]
    for m in ("Must", "Should", "Could", "Won't"):
        o.append(f"| {m} | {c[m]} | {pts[m]} | {RELEASE[m]} |")
    o += [f"| **Total** | **{len(STORIES)}** | **{sum(pts.values())}** | |", "",
          "**Règle** — *Must* : sans elle, le processus cible ne fonctionne pas (MVP) ; *Should* : forte valeur, contournement possible ; "
          "*Could* : confort ; *Won't* : exclu de cette version. Points : estimation relative (Fibonacci), à recalibrer avec l'équipe.", "",
          "## Vue d'ensemble", "", "| ID | Épic | Story | Besoin | MoSCoW | Pts |", "|---|---|---|---|---|---|"]
    for s in STORIES:
        o.append(f"| US{s[0]:02d} | {s[1]} | {s[2]} | {s[3]} | {s[8]} | {s[9]} |")
    for eid, (ename, edesc) in EPICS.items():
        o += ["", f"## Épic {eid} — {ename}", "", f"_{edesc}_"]
        for s in [x for x in STORIES if x[1] == eid]:
            sid, _, title, bf, role, want, why, acs, moscow, p = s
            o += ["", f"### US{sid:02d} — {title} ({moscow})", "",
                  f"**Épic :** {ename} · **Besoin :** {bf} · **Points :** {p} · **Label :** {LABEL[moscow]}", "",
                  f"> En tant que **{role}**, je veux **{want}** afin de **{why}**.", ""]
            o += [f"- **Critère {i}** : {a}" for i, a in enumerate(acs, 1)]
    (ROOT / "backlog" / "user-stories.md").write_text("\n".join(o) + "\n", encoding="utf-8")


def write_csv():
    with open(ROOT / "backlog" / "jira-import.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["Issue Id", "Issue Type", "Summary", "Description", "Priority", "Labels", "Story Points", "Parent"])
        for i, (eid, (ename, edesc)) in enumerate(EPICS.items(), 1):
            w.writerow([100 + i, "Epic", ename, edesc, "Medium", "", "", ""])
        parent = {eid: 100 + i for i, eid in enumerate(EPICS, 1)}
        for s in STORIES:
            sid, ep, title, bf, _, _, _, _, moscow, pts = s
            w.writerow([sid, "Story", f"US{sid:02d} - {title}", story_description(s), PRIORITY[moscow],
                        f"{LABEL[moscow]} {bf.replace(' ', '-')}", pts, parent[ep]])


def main():
    for d in ("bpmn", "bpmn/img", "backlog"):
        (ROOT / d).mkdir(parents=True, exist_ok=True)
    models = [("AsIs", "as-is", "AtlasBoissons - Processus AS-IS (situation actuelle)",
               AS_IS_LANES, AS_IS_NODES, AS_IS_EDGES, AS_IS_ANNOTS),
              ("ToBe", "to-be", "AtlasBoissons - Processus TO-BE (cible avec ERP)",
               TO_BE_LANES, TO_BE_NODES, TO_BE_EDGES, [])]
    for pid, fname, title, lanes, nodes, edges, annots in models:
        (ROOT / "bpmn" / f"{fname}.bpmn").write_text(build_bpmn(pid, title, lanes, nodes, edges, annots), encoding="utf-8")
        (ROOT / "bpmn" / "img" / f"{fname}.svg").write_text(build_svg(title, lanes, nodes, edges, annots), encoding="utf-8")
    write_backlog()
    write_csv()
    assert [s[0] for s in STORIES] == list(range(1, len(STORIES) + 1))
    print("OK : bpmn/*.bpmn, bpmn/img/*.svg, backlog/user-stories.md, backlog/jira-import.csv")


if __name__ == "__main__":
    main()
