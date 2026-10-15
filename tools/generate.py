#!/usr/bin/env python3
"""Génère les artefacts du projet à partir d'une source unique :
  - bpmn/as-is.bpmn, bpmn/to-be.bpmn   (BPMN 2.0 avec diagramme DI, ouvrables dans Camunda Modeler)
  - backlog/user-stories.md            (backlog lisible, groupé par epic)
  - backlog/jira-import.csv            (import CSV Jira : epics + stories)

Usage : python tools/generate.py
"""
import csv
from collections import Counter
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

ROOT = Path(__file__).resolve().parent.parent

# --------------------------------------------------------------------------
# 1. BPMN
# --------------------------------------------------------------------------
LANE_H, LANE_X, X0, PITCH = 140, 30, 160, 170
SIZES = {"event": (36, 36), "gateway": (50, 50), "task": (140, 80)}
KIND = {
    "startEvent": "event", "endEvent": "event", "exclusiveGateway": "gateway",
    "task": "task", "userTask": "task", "serviceTask": "task", "manualTask": "task",
}


def build_bpmn(pid, title, lanes, nodes, edges):
    by_id = {n[0]: n for n in nodes}
    max_col = max(n[4] for n in nodes)
    width = X0 + max_col * PITCH + 120
    height = len(lanes) * LANE_H

    def geom(nid):
        _, typ, _, lane, col, *_ = by_id[nid]
        w, h = SIZES[KIND[typ]]
        return X0 + col * PITCH, lane * LANE_H + LANE_H // 2, w, h, lane, col

    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL" '
           'xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI" '
           'xmlns:dc="http://www.omg.org/spec/DD/20100524/DC" '
           'xmlns:di="http://www.omg.org/spec/DD/20100524/DI" '
           f'id="Defs_{pid}" targetNamespace="http://amoa.example/digitalisation-commandes">',
           f'  <bpmn:collaboration id="Collab_{pid}">',
           f'    <bpmn:participant id="Part_{pid}" name={quoteattr(title)} processRef="Process_{pid}" />',
           '  </bpmn:collaboration>',
           f'  <bpmn:process id="Process_{pid}" isExecutable="false">',
           '    <bpmn:laneSet id="LaneSet_1">']
    for i, lname in enumerate(lanes):
        out.append(f'      <bpmn:lane id="Lane_{i}" name={quoteattr(lname)}>')
        for n in nodes:
            if n[3] == i:
                out.append(f'        <bpmn:flowNodeRef>{n[0]}</bpmn:flowNodeRef>')
        out.append('      </bpmn:lane>')
    out.append('    </bpmn:laneSet>')
    for n in nodes:
        nid, typ, name, *_ = n
        doc = n[5] if len(n) > 5 else None
        if doc:
            out += [f'    <bpmn:{typ} id="{nid}" name={quoteattr(name)}>',
                    f'      <bpmn:documentation>{escape(doc)}</bpmn:documentation>',
                    f'    </bpmn:{typ}>']
        else:
            out.append(f'    <bpmn:{typ} id="{nid}" name={quoteattr(name)} />')
    for src, tgt, label in edges:
        lab = f' name={quoteattr(label)}' if label else ''
        out.append(f'    <bpmn:sequenceFlow id="Flow_{src}_{tgt}"{lab} sourceRef="{src}" targetRef="{tgt}" />')
    out.append('  </bpmn:process>')

    out += ['  <bpmndi:BPMNDiagram id="Diagram_1">',
            f'    <bpmndi:BPMNPlane id="Plane_1" bpmnElement="Collab_{pid}">',
            f'      <bpmndi:BPMNShape id="Part_{pid}_di" bpmnElement="Part_{pid}" isHorizontal="true">',
            f'        <dc:Bounds x="0" y="0" width="{width}" height="{height}" />',
            '      </bpmndi:BPMNShape>']
    for i in range(len(lanes)):
        out += [f'      <bpmndi:BPMNShape id="Lane_{i}_di" bpmnElement="Lane_{i}" isHorizontal="true">',
                f'        <dc:Bounds x="{LANE_X}" y="{i * LANE_H}" width="{width - LANE_X}" height="{LANE_H}" />',
                '      </bpmndi:BPMNShape>']
    for n in nodes:
        cx, cy, w, h, *_ = geom(n[0])
        extra = ' isMarkerVisible="true"' if n[1] == "exclusiveGateway" else ''
        out += [f'      <bpmndi:BPMNShape id="{n[0]}_di" bpmnElement="{n[0]}"{extra}>',
                f'        <dc:Bounds x="{cx - w // 2}" y="{cy - h // 2}" width="{w}" height="{h}" />',
                '      </bpmndi:BPMNShape>']
    for src, tgt, _ in edges:
        scx, scy, sw, sh, sl, sc = geom(src)
        tcx, tcy, tw, th, tl, tc = geom(tgt)
        if sc < tc and sl == tl:
            pts = [(scx + sw // 2, scy), (tcx - tw // 2, tcy)]
        elif sc == tc:
            down = tl > sl
            pts = [(scx, scy + (sh // 2 if down else -sh // 2)), (tcx, tcy + (-th // 2 if down else th // 2))]
        elif sc < tc:
            down = tl > sl
            pts = [(scx + sw // 2, scy), (tcx, scy), (tcx, tcy + (-th // 2 if down else th // 2))]
        elif sl == tl:  # boucle de retour dans la même lane
            yb = sl * LANE_H + LANE_H - 12
            pts = [(scx, scy + sh // 2), (scx, yb), (tcx, yb), (tcx, tcy + th // 2)]
        else:  # retour vers une autre lane
            down = tl > sl
            pts = [(scx, scy + (sh // 2 if down else -sh // 2)), (scx, tcy), (tcx + tw // 2, tcy)]
        out.append(f'      <bpmndi:BPMNEdge id="Flow_{src}_{tgt}_di" bpmnElement="Flow_{src}_{tgt}">')
        out += [f'        <di:waypoint x="{x}" y="{y}" />' for x, y in pts]
        out.append('      </bpmndi:BPMNEdge>')
    out += ['    </bpmndi:BPMNPlane>', '  </bpmndi:BPMNDiagram>', '</bpmn:definitions>', '']
    return "\n".join(out)


AS_IS_LANES = ["Distributeur (client)", "Commercial terrain", "ADV (administration des ventes)",
               "Entrepôt / préparation", "Livreur", "Facturation / compta"]
AS_IS_NODES = [
    ("s", "startEvent", "Besoin de réapprovisionnement", 0, 0),
    ("t1", "task", "Passer commande (tél., WhatsApp, e-mail)", 0, 1,
     "IRRITANT : canaux multiples non structurés, pas de catalogue ni de prix visibles, commande hors horaires perdue."),
    ("t2", "manualTask", "Noter la commande (carnet / Excel)", 1, 2,
     "IRRITANT : 1re saisie manuelle, risque d'erreur de référence/quantité, pas de trace partagée."),
    ("t3", "manualTask", "Ressaisir la commande dans l'ERP", 2, 3,
     "IRRITANT : RESSAISIE (2e saisie), délai de 2 à 24 h, principale source d'erreurs de commande."),
    ("g1", "exclusiveGateway", "Stock et encours OK ?", 2, 4,
     "IRRITANT : contrôle réalisé APRÈS la prise de commande, découverte tardive des ruptures et blocages crédit."),
    ("t4", "manualTask", "Rappeler le client (rupture / blocage)", 1, 5,
     "IRRITANT : allers-retours téléphoniques, délai d'arbitrage, perte de vente."),
    ("t5", "manualTask", "Préparer la commande (bon papier)", 3, 5,
     "IRRITANT : bon imprimé (ressaisie des modifications), picking sans guidage."),
    ("t6", "manualTask", "Livrer et faire signer le BL papier", 4, 6,
     "IRRITANT : BL papier perdu/illisible, pas de preuve de livraison horodatée."),
    ("g2", "exclusiveGateway", "Écart / litige ?", 4, 7),
    ("t7", "manualTask", "Traiter le litige (avoir, retour)", 2, 8,
     "IRRITANT : litiges détectés tardivement, traitement par e-mail/téléphone, délai d'avoir élevé."),
    ("t8", "manualTask", "Saisir la facture manuellement", 5, 9,
     "IRRITANT : 3e saisie à partir du BL papier, retard de facturation, DSO allongé."),
    ("e", "endEvent", "Commande facturée", 5, 10),
]
AS_IS_EDGES = [
    ("s", "t1", ""), ("t1", "t2", ""), ("t2", "t3", ""), ("t3", "g1", ""),
    ("g1", "t4", "Non"), ("g1", "t5", "Oui"), ("t4", "t2", "Commande modifiée"),
    ("t5", "t6", ""), ("t6", "g2", ""), ("g2", "t7", "Oui"), ("g2", "t8", "Non"),
    ("t7", "t8", ""), ("t8", "e", ""),
]

TO_BE_LANES = ["Distributeur (portail / app)", "Plateforme + ERP (automatique)",
               "ADV (exceptions)", "Entrepôt / préparation", "Livreur"]
TO_BE_NODES = [
    ("s", "startEvent", "Besoin de réapprovisionnement", 0, 0),
    ("a1", "userTask", "Créer la commande sur le portail (catalogue, prix, historique)", 0, 1,
     "GAIN : saisie unique à la source, prix négociés affichés, recommande en 1 clic (US-006, US-007)."),
    ("a2", "serviceTask", "Contrôler stock, encours et prix en temps réel", 1, 2,
     "GAIN : contrôle immédiat à la validation, plus de découverte tardive (US-012, US-013)."),
    ("g1", "exclusiveGateway", "Contrôles OK ?", 1, 3),
    ("a3", "userTask", "Traiter l'exception (rupture, plafond de crédit)", 2, 4,
     "GAIN : ADV ne traite que les exceptions via une file dédiée (US-016)."),
    ("a4", "userTask", "Valider la proposition (substitution, report, acompte)", 0, 5,
     "GAIN : arbitrage asynchrone dans le portail (US-014)."),
    ("a5", "serviceTask", "Confirmer la commande et notifier le client", 1, 6,
     "GAIN : accusé immédiat par e-mail/SMS, transmission automatique à l'ERP (US-015, US-025)."),
    ("a6", "userTask", "Préparer la commande (liste de picking sur tablette)", 3, 7,
     "GAIN : picking guidé, plus de bon papier (US-018)."),
    ("a7", "userTask", "Livrer et collecter la preuve de livraison électronique", 4, 8,
     "GAIN : e-POD horodatée avec signature et photo, écarts saisis sur place (US-020)."),
    ("g2", "exclusiveGateway", "Écart constaté ?", 4, 9),
    ("a8", "userTask", "Traiter l'écart (avoir, retour)", 2, 10,
     "GAIN : litige tracé et traité dans l'outil, avoir en quelques heures (US-023)."),
    ("a9", "serviceTask", "Générer et envoyer la facture électronique", 1, 11,
     "GAIN : facture automatique à la livraison, DSO réduit (US-022)."),
    ("e", "endEvent", "Commande livrée et facturée", 1, 12),
]
TO_BE_EDGES = [
    ("s", "a1", ""), ("a1", "a2", ""), ("a2", "g1", ""), ("g1", "a5", "Oui"),
    ("g1", "a3", "Non"), ("a3", "a4", ""), ("a4", "a5", "Proposition acceptée"),
    ("a5", "a6", ""), ("a6", "a7", ""), ("a7", "g2", ""), ("g2", "a8", "Oui"),
    ("g2", "a9", "Non"), ("a8", "a9", ""), ("a9", "e", ""),
]

# --------------------------------------------------------------------------
# 2. Backlog (25 user stories, MoSCoW)
# --------------------------------------------------------------------------
EPICS = {
    "E1": ("Accès et comptes", "Authentification, comptes clients et habilitations."),
    "E2": ("Catalogue et tarifs", "Consultation du catalogue, prix négociés, recherche."),
    "E3": ("Prise de commande", "Création, modification et réutilisation des commandes (portail et terrain)."),
    "E4": ("Contrôles et validation", "Contrôle stock/crédit, confirmation et gestion des exceptions."),
    "E5": ("Préparation et livraison", "Planification, picking, suivi et preuve de livraison."),
    "E6": ("Facturation et litiges", "Facture automatique et traitement des écarts."),
    "E7": ("Pilotage et intégration", "Interface ERP et tableau de bord des indicateurs."),
}
CLIENT, ADV, COM, ENT, LIV = ("distributeur (client)", "gestionnaire ADV", "commercial terrain",
                              "préparateur d'entrepôt", "livreur")
# (id, epic, titre, rôle, je veux, afin de, [critères], moscow, points)
STORIES = [
    (1, "E1", "Se connecter de façon sécurisée", CLIENT,
     "me connecter au portail avec mon identifiant et mon mot de passe",
     "accéder à mes données de commande en toute sécurité",
     ["Étant donné un compte actif, quand je saisis des identifiants valides, alors j'accède à mon espace en moins de 3 s.",
      "Quand je saisis 5 fois un mot de passe erroné, alors le compte est verrouillé 15 min et je suis notifié par e-mail.",
      "Quand je demande la réinitialisation, alors je reçois un lien valable 1 h à usage unique."], "Must", 3),
    (2, "E1", "Gérer les comptes clients et les droits", ADV,
     "créer des comptes clients et attribuer des rôles (acheteur, valideur, lecture seule)",
     "que chaque utilisateur n'accède qu'aux actions autorisées",
     ["Étant donné un client, quand je crée un utilisateur avec le rôle « acheteur », alors il peut créer mais pas valider une commande au-dessus du seuil défini.",
      "Quand je désactive un compte, alors ses sessions sont fermées immédiatement.",
      "Chaque modification de droits est journalisée (qui, quand, quoi)."], "Should", 5),
    (3, "E2", "Consulter le catalogue avec disponibilité", CLIENT,
     "consulter le catalogue produits avec le statut de disponibilité (en stock, limité, rupture)",
     "choisir des produits que je pourrai effectivement recevoir",
     ["Quand j'ouvre le catalogue, alors chaque produit affiche photo, référence, format/conditionnement et disponibilité.",
      "La disponibilité est synchronisée avec l'ERP avec un décalage maximal de 15 min.",
      "Un produit en rupture est affiché mais non ajoutable au panier (ou avec avertissement selon paramétrage)."], "Must", 5),
    (4, "E2", "Afficher mes prix négociés et promotions", CLIENT,
     "voir mes prix nets, remises et promotions en cours",
     "connaître le montant exact de ma commande avant validation",
     ["Étant donné un client avec grille tarifaire spécifique, alors le prix affiché est celui de sa grille, identique à celui facturé.",
      "Une promotion active affiche sa date de fin et s'applique automatiquement au panier.",
      "Aucun prix d'un autre client n'est jamais visible."], "Must", 5),
    (5, "E2", "Rechercher et filtrer le catalogue", CLIENT,
     "rechercher par mot-clé, référence, marque, famille et format",
     "retrouver un produit en moins de 10 secondes",
     ["Quand je saisis 3 caractères, alors des suggestions apparaissent en moins de 1 s.",
      "Je peux combiner au moins 3 filtres (marque, famille, format).",
      "Une recherche sans résultat propose des produits proches ou l'historique d'achat."], "Should", 3),
    (6, "E3", "Créer une commande en ligne", CLIENT,
     "composer un panier, choisir la date de livraison souhaitée et valider ma commande",
     "passer commande 24h/24 sans appeler ni envoyer d'e-mail",
     ["Quand j'ajoute des produits, alors les quantités sont contrôlées par multiples de conditionnement (ex. colis de 6, palette).",
      "Quand je valide, alors un numéro de commande unique est généré et la commande est enregistrée en moins de 2 s.",
      "Le panier est sauvegardé automatiquement si je quitte la page.",
      "Une commande passée hors horaires est prise en compte avec la date de livraison la plus proche possible."], "Must", 8),
    (7, "E3", "Recommander depuis l'historique", CLIENT,
     "dupliquer une commande précédente en un clic",
     "gagner du temps sur mes commandes récurrentes",
     ["Quand je clique sur « Recommander », alors le panier est prérempli avec les mêmes lignes.",
      "Les produits devenus indisponibles ou dont le prix a changé sont signalés avant validation.",
      "L'historique conserve au moins 24 mois de commandes."], "Must", 3),
    (8, "E3", "Programmer des commandes récurrentes", CLIENT,
     "planifier une commande type à fréquence fixe (hebdomadaire, mensuelle)",
     "automatiser mes réapprovisionnements réguliers",
     ["Quand je crée un modèle récurrent, alors une commande est générée automatiquement 48 h avant la date de livraison.",
      "Je reçois une notification et peux modifier ou annuler la commande jusqu'à J-1 midi.",
      "Une commande récurrente est soumise aux mêmes contrôles stock et crédit."], "Could", 5),
    (9, "E3", "Saisir une commande pour un client depuis le terrain", COM,
     "saisir une commande sur tablette/mobile chez le client, y compris hors connexion",
     "supprimer le carnet papier et la ressaisie par l'ADV",
     ["Étant donné une absence de réseau, quand je saisis une commande, alors elle est stockée localement et synchronisée dès le retour de la connexion.",
      "La commande saisie suit le même flux de contrôle que celle du portail.",
      "Le client reçoit une confirmation par e-mail/SMS."], "Should", 8),
    (10, "E3", "Modifier ou annuler une commande avant préparation", CLIENT,
     "modifier ou annuler ma commande tant qu'elle n'est pas en préparation",
     "corriger une erreur sans appeler l'ADV",
     ["Étant donné une commande au statut « Confirmée », quand je la modifie, alors les contrôles stock/crédit sont rejoués.",
      "Étant donné une commande « En préparation », alors la modification est refusée avec un message expliquant la marche à suivre.",
      "Chaque modification est historisée et notifiée à l'entrepôt."], "Should", 3),
    (11, "E3", "Gérer les consignes et emballages", CLIENT,
     "voir et déclarer les consignes (fûts, casiers, palettes) à reprendre avec ma commande",
     "que ma comptabilité de consignes soit juste",
     ["Le panier affiche le montant de consigne par ligne et en total.",
      "Je peux déclarer des emballages vides à reprendre à la livraison.",
      "Le solde de consignes du client est consultable et rapproché de la facture."], "Should", 5),
    (12, "E4", "Contrôler automatiquement le stock à la validation", ADV,
     "que le système vérifie le stock disponible dès la validation de la commande",
     "ne plus découvrir les ruptures après coup",
     ["Quand le client valide, alors le stock est interrogé en temps réel et les quantités sont réservées pour les lignes disponibles.",
      "Une ligne en rupture déclenche un statut d'exception sans bloquer le reste de la commande.",
      "La réservation expire si la commande n'est pas confirmée sous 30 min."], "Must", 5),
    (13, "E4", "Contrôler automatiquement l'encours et le plafond de crédit", ADV,
     "que le système compare le montant de la commande à l'encours et au plafond autorisé",
     "limiter le risque d'impayé sans traitement manuel systématique",
     ["Quand encours + commande ≤ plafond et sans impayé échu, alors la commande est validée automatiquement.",
      "Dans le cas contraire, la commande passe en « En attente de validation ADV » avec le motif.",
      "Le client voit un message clair sans détail sensible sur son encours."], "Must", 5),
    (14, "E4", "Proposer substitution ou livraison partielle", CLIENT,
     "recevoir une proposition de produit de substitution ou de livraison partielle en cas de rupture",
     "ne pas perdre ma commande entière",
     ["Quand une ligne est en rupture, alors le portail propose jusqu'à 3 substituts paramétrés ou une livraison partielle.",
      "Je peux accepter/refuser chaque proposition en ligne ; sans réponse sous 4 h ouvrées, l'ADV est alertée.",
      "Mon choix met à jour la commande et le prix."], "Could", 5),
    (15, "E4", "Confirmer automatiquement et notifier", CLIENT,
     "recevoir immédiatement une confirmation de ma commande par e-mail ou SMS",
     "avoir la certitude que ma commande est prise en compte",
     ["Quand la commande est validée, alors une confirmation contenant n°, lignes, montant et date de livraison est envoyée en moins de 1 min.",
      "Les canaux de notification sont paramétrables par client.",
      "Un échec d'envoi est journalisé et réessayé 3 fois."], "Must", 3),
    (16, "E4", "Traiter les exceptions dans une file dédiée", ADV,
     "disposer d'une file des commandes en exception (rupture, crédit, prix) triée par urgence",
     "me concentrer uniquement sur les cas nécessitant mon arbitrage",
     ["La file affiche motif, client, montant, ancienneté et date de livraison demandée.",
      "Je peux valider, refuser ou modifier la commande avec commentaire ; le client est notifié.",
      "Une exception non traitée après 2 h ouvrées déclenche une alerte au responsable ADV."], "Should", 5),
    (17, "E5", "Planifier le créneau de livraison", CLIENT,
     "choisir parmi les créneaux de livraison disponibles pour ma tournée",
     "recevoir ma livraison quand je peux la réceptionner",
     ["Les créneaux proposés tiennent compte de la tournée du secteur et de la capacité du jour.",
      "Un créneau est réservé à la validation de la commande.",
      "Le délai minimum de commande (cut-off) est paramétrable par zone."], "Should", 5),
    (18, "E5", "Préparer via liste de picking sur tablette", ENT,
     "recevoir la liste de picking sur tablette, ordonnée par emplacement, et la valider ligne à ligne",
     "préparer plus vite et sans papier",
     ["Quand une commande est confirmée, alors elle apparaît dans la file de préparation du jour.",
      "Je scanne le code produit pour valider une ligne ; une quantité différente exige un motif.",
      "À la clôture, le statut passe à « Prête à expédier » et le client est notifié."], "Must", 5),
    (19, "E5", "Suivre le statut de ma commande", CLIENT,
     "consulter à tout moment le statut de ma commande (confirmée, en préparation, en livraison, livrée)",
     "ne plus appeler pour savoir où elle en est",
     ["Chaque changement de statut est horodaté et visible dans le détail de la commande.",
      "Le statut est mis à jour en moins de 1 min après l'action de l'entrepôt ou du livreur.",
      "Je peux filtrer mes commandes par statut et période."], "Must", 3),
    (20, "E5", "Collecter une preuve de livraison électronique", LIV,
     "faire signer le client sur mon terminal, prendre une photo et saisir les écarts sur place",
     "supprimer le BL papier et sécuriser la livraison",
     ["Quand je finalise la livraison, alors signature, nom du signataire, horodatage et position sont enregistrés.",
      "Je peux déclarer un écart (quantité, casse, refus) par ligne avec photo.",
      "Le BL numérique est accessible au client et à l'ADV immédiatement et fonctionne hors ligne."], "Must", 5),
    (21, "E5", "Suivre la position du livreur et l'heure d'arrivée", CLIENT,
     "voir la position du livreur et l'heure d'arrivée estimée",
     "préparer la réception de ma livraison",
     ["L'ETA est recalculée toutes les 5 min.",
      "Le suivi n'est visible que pendant la tournée du client.",
      "(Hors périmètre de la première version, à réévaluer après la phase 2.)"], "Won't", 8),
    (22, "E6", "Générer automatiquement la facture", "responsable facturation",
     "que la facture soit générée et envoyée automatiquement dès la livraison confirmée",
     "réduire les délais de facturation et les erreurs de saisie",
     ["Quand l'e-POD est finalisée, alors la facture est générée avec les quantités réellement livrées et les prix de la commande.",
      "La facture est envoyée au client en PDF (et structurée selon exigence réglementaire) et archivée.",
      "Les commandes avec écart restent en attente jusqu'à traitement de l'écart."], "Must", 5),
    (23, "E6", "Déclarer et suivre un litige", CLIENT,
     "déclarer un écart ou un produit endommagé depuis le portail, avec photo, et suivre son traitement",
     "obtenir rapidement un avoir ou un remplacement",
     ["Je peux ouvrir un litige sur une commande livrée dans un délai de 48 h avec motif et pièce jointe.",
      "L'ADV voit le litige dans sa file et peut décider avoir, remplacement ou rejet ; je suis notifié.",
      "Un avoir validé est généré automatiquement et rattaché à la facture."], "Should", 5),
    (24, "E7", "Suivre les indicateurs sur un tableau de bord", "responsable de projet / direction",
     "consulter un tableau de bord (taux d'erreur, délai de traitement, % commandes digitales, commandes en exception)",
     "piloter les bénéfices de la digitalisation",
     ["Le tableau de bord affiche les KPI définis dans la note de cadrage avec leur valeur de référence (baseline) et leur cible.",
      "Les données sont actualisées au moins une fois par jour.",
      "Les indicateurs sont filtrables par période, zone et commercial et exportables en CSV."], "Could", 5),
    (25, "E7", "Intégrer le portail à l'ERP", "responsable SI",
     "que le portail échange avec l'ERP (clients, produits, prix, stocks, commandes, factures)",
     "garantir une donnée unique et supprimer les ressaisies",
     ["Les commandes validées sont transmises à l'ERP en moins de 1 min et un accusé de réception est tracé.",
      "Les référentiels (produits, prix, stocks) sont synchronisés selon la fréquence définie (stocks ≤ 15 min).",
      "Toute erreur d'échange est journalisée, alerte l'équipe SI et peut être rejouée sans doublon (idempotence)."], "Must", 13),
]
PRIORITY = {"Must": "Highest", "Should": "High", "Could": "Medium", "Won't": "Low"}
RELEASE = {"Must": "MVP", "Should": "Release-2", "Could": "Release-3", "Won't": "Hors-perimetre"}


def story_description(s):
    sid, ep, title, role, want, why, acs, moscow, pts = s
    lines = [f"En tant que {role}, je veux {want} afin de {why}.", "", "Critères d'acceptation :"]
    lines += [f"* {a}" for a in acs]
    return "\n".join(lines)


def write_backlog():
    out = ["# Backlog produit — 25 user stories (MoSCoW)", "",
           "> Fichier généré par `tools/generate.py`. Ne pas éditer à la main : modifier la source puis régénérer.", ""]
    c = Counter(s[7] for s in STORIES)
    pts = Counter()
    for s in STORIES:
        pts[s[7]] += s[8]
    out += ["## Synthèse de priorisation", "",
            "| MoSCoW | Stories | Points | Release |", "|---|---|---|---|"]
    for m in ("Must", "Should", "Could", "Won't"):
        out.append(f"| {m} | {c[m]} | {pts[m]} | {RELEASE[m]} |")
    out.append(f"| **Total** | **{len(STORIES)}** | **{sum(pts.values())}** | |")
    out += ["", "**Règle de priorisation** — *Must* : sans elle, le processus cible ne fonctionne pas (MVP) ; "
            "*Should* : forte valeur, contournement possible ; *Could* : confort, si capacité ; "
            "*Won't* : exclu de cette version, tracé pour la suite.", "",
            "**Estimation** — points de complexité relative (suite de Fibonacci), à recalibrer avec l'équipe lors du premier raffinement.", ""]
    out += ["## Vue d'ensemble", "", "| ID | Epic | Story | MoSCoW | Pts |", "|---|---|---|---|---|"]
    for s in STORIES:
        out.append(f"| US-{s[0]:03d} | {s[1]} | {s[2]} | {s[7]} | {s[8]} |")
    for eid, (ename, edesc) in EPICS.items():
        out += ["", f"## {eid} — {ename}", "", f"_{edesc}_"]
        for s in [x for x in STORIES if x[1] == eid]:
            sid, _, title, role, want, why, acs, moscow, p = s
            out += ["", f"### US-{sid:03d} — {title}", "",
                    f"**Priorité :** {moscow} · **Points :** {p} · **Release :** {RELEASE[moscow]}", "",
                    f"> En tant que **{role}**, je veux **{want}** afin de **{why}**.", "",
                    "**Critères d'acceptation**", ""]
            out += [f"{i}. {a}" for i, a in enumerate(acs, 1)]
    (ROOT / "backlog" / "user-stories.md").write_text("\n".join(out) + "\n", encoding="utf-8")


def write_csv():
    # BOM pour qu'Excel et Jira lisent correctement les accents.
    with open(ROOT / "backlog" / "jira-import.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["Issue Id", "Issue Type", "Summary", "Description", "Priority", "Labels", "Story Points", "Parent"])
        for i, (eid, (ename, edesc)) in enumerate(EPICS.items(), 1):
            w.writerow([100 + i, "Epic", f"{eid} - {ename}", edesc, "Medium", "", "", ""])
        parent = {eid: 100 + i for i, eid in enumerate(EPICS, 1)}
        for s in STORIES:
            sid, ep, title, _, _, _, _, moscow, pts = s
            w.writerow([sid, "Story", f"US-{sid:03d} - {title}", story_description(s), PRIORITY[moscow],
                        f"MoSCoW-{moscow.replace(chr(39), '')} {RELEASE[moscow]}", pts, parent[ep]])


def main():
    for d in ("bpmn", "backlog"):
        (ROOT / d).mkdir(exist_ok=True)
    (ROOT / "bpmn" / "as-is.bpmn").write_text(
        build_bpmn("AsIs", "AS-IS - Prise de commande distributeur (situation actuelle)",
                   AS_IS_LANES, AS_IS_NODES, AS_IS_EDGES), encoding="utf-8")
    (ROOT / "bpmn" / "to-be.bpmn").write_text(
        build_bpmn("ToBe", "TO-BE - Prise de commande digitalisée (cible)",
                   TO_BE_LANES, TO_BE_NODES, TO_BE_EDGES), encoding="utf-8")
    write_backlog()
    write_csv()
    assert len(STORIES) == 25 and [s[0] for s in STORIES] == list(range(1, 26))
    print("OK : bpmn/as-is.bpmn, bpmn/to-be.bpmn, backlog/user-stories.md, backlog/jira-import.csv")


if __name__ == "__main__":
    main()
