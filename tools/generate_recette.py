"""Génère le cahier de recette (docs/05) et le classeur Excel de suivi (recette/).

Usage : py -m pip install xlsxwriter puis py tools/generate_recette.py
"""
from pathlib import Path

import xlsxwriter

ROOT = Path(__file__).resolve().parent.parent
E1, E2, E3 = "Gestion des commandes", "Livraison et stock", "Facturation et suivi"

# story, critère, épic, acteur, titre, prérequis, étapes, résultat attendu, criticité
CAS = [
    ("US01", "C1", E1, "Commercial", "Enregistrer une commande", "Client CLI-001 existant", "Choisir CLI-001 ; ajouter 10 EAU-150 ; enregistrer", "Commande « Enregistrée » avec un numéro unique ; montant de 400 MAD", "Bloquant"),
    ("US01", "C2", E1, "Commercial", "Confirmer une commande sous le seuil", "Commande « Enregistrée » de 400 MAD, stock suffisant", "Confirmer la commande", "Statut « Confirmée », sans demande d'approbation", "Bloquant"),
    ("US01", "C2", E1, "Commercial", "Cas limite : montant égal au seuil", "Commande « Enregistrée » de 500 EAU-150 (20 000 MAD)", "Confirmer la commande", "Statut « Confirmée » : le seuil n'est pas dépassé (RG3)", "Majeur"),
    ("US04", "C1", E1, "Commercial", "Confirmer une commande au-dessus du seuil", "Commande « Enregistrée » de 600 EAU-150 (24 000 MAD)", "Confirmer la commande", "Statut « À valider » ; le responsable est notifié", "Bloquant"),
    ("US04", "C2", E1, "Responsable", "Approuver une commande importante", "Commande « À valider »", "Ouvrir la commande ; approuver", "Statut « Confirmée » ; le commercial est informé", "Bloquant"),
    ("US04", "C2", E1, "Responsable", "Refuser une commande importante", "Commande « À valider »", "Ouvrir la commande ; refuser avec un motif", "Statut « Annulée » ; le commercial est informé du motif", "Majeur"),
    ("US05", "C1", E2, "Commercial", "Consulter le stock disponible", "EAU-150 : 1 000 en stock, 100 réservés", "Rechercher EAU-150 par référence, puis par nom", "900 unités disponibles dans les deux cas (RG5)", "Bloquant"),
    ("US05", "C2", E2, "Commercial", "Stock à jour après une livraison", "Livraison de 10 EAU-150 validée", "Actualiser l'écran de stock", "La sortie de 10 unités est visible en moins de 1 minute", "Majeur"),
    ("US06", "C1", E2, "Commercial", "Alerter en cas de rupture", "SOD-033 : 50 disponibles", "Saisir 60 SOD-033 ; valider la ligne", "Alerte affichée avec la quantité disponible (50)", "Bloquant"),
    ("US06", "C2", E2, "Commercial", "Réduire la quantité après une alerte", "Alerte affichée sur SOD-033", "Réduire la quantité à 50 ; enregistrer", "Commande enregistrée pour 50 unités", "Majeur"),
    ("US06", "C2", E2, "Commercial", "Accepter un reliquat", "Alerte affichée sur SOD-033", "Accepter le reliquat ; enregistrer", "Commande enregistrée : 50 à livrer et 10 en reliquat", "Majeur"),
    ("US06", "C3", E2, "Commercial", "Abandonner la commande", "Alerte affichée, le client refuse l'ajustement", "Abandonner la commande", "Statut « Annulée »", "Majeur"),
    ("US08", "C1", E2, "Magasinier", "Créer le bon de livraison", "Commande « Enregistrée », stock suffisant", "Confirmer la commande (commercial) ; ouvrir la liste des bons", "Un bon de livraison numéroté est créé", "Bloquant"),
    ("US08", "C2", E2, "Magasinier", "Lire le bon de livraison", "Bon de livraison créé", "Afficher le bon sur tablette ; l'imprimer", "Articles, quantités, client et adresse sont présents et justes", "Majeur"),
    ("US08", "C3", E2, "Magasinier", "Démarrer la préparation", "Bon de livraison créé", "Démarrer la préparation ; tenter de modifier la commande", "Statut « En préparation » ; la modification est refusée (RG6)", "Majeur"),
    ("US09", "C1", E2, "Magasinier", "Valider la livraison", "Commande de 10 EAU-150 « En préparation » ; stock physique de 1 000", "Valider la livraison", "Statut « Livrée » ; stock physique de 990 (RG4)", "Bloquant"),
    ("US09", "C2", E2, "Magasinier", "Déclencher la facture", "Livraison validée", "Ouvrir la commande livrée", "Facture générée sans nouvelle saisie", "Bloquant"),
    ("US10", "C1", E2, "Magasinier", "Enregistrer une livraison partielle", "Commande de 20 EAU-150 « En préparation »", "Saisir 15 unités livrées ; valider", "Reliquat de 5 ouvert ; stock physique diminué de 15", "Bloquant"),
    ("US10", "C2", E2, "Comptable", "Facturer les quantités livrées", "Livraison partielle : 15 sur 20", "Ouvrir la facture générée", "Facture de 15 unités, et non de 20 (RG7)", "Bloquant"),
    ("US11", "C1", E3, "Comptable", "Contrôler le contenu de la facture", "Livraison validée", "Comparer la facture à la commande et à la livraison", "Client, articles, quantités livrées, prix et TVA sont justes", "Bloquant"),
    ("US11", "C2", E3, "Comptable", "Refuser une facture avant livraison", "Commande « Confirmée », non livrée", "Tenter de facturer la commande", "Action refusée (RG2)", "Bloquant"),
    ("US12", "C1", E3, "Comptable", "Corriger puis valider une facture", "Facture « Brouillon »", "Ouvrir ; corriger ; valider", "La correction est enregistrée et la facture est prête à l'envoi", "Majeur"),
    ("US12", "C2", E3, "Comptable", "Envoyer la facture", "Facture validée ; e-mail du client renseigné", "Envoyer la facture", "PDF reçu ; facture « Envoyée » ; commande « Facturée »", "Bloquant"),
    ("US13", "C1", E3, "Commercial", "Suivre l'état d'une commande", "Commande passée par plusieurs statuts", "Ouvrir le détail de la commande", "Statut actuel et historique daté affichés", "Majeur"),
    ("US13", "C2", E3, "Commercial", "Filtrer les commandes", "Commandes de plusieurs clients et statuts", "Filtrer par statut, puis par client", "Seules les commandes correspondantes apparaissent", "Mineur"),
]
N = len(CAS)
STORIES = sorted({c[0] for c in CAS})
assert len(STORIES) == 10  # les 10 stories Must du MVP
STATUTS = ["À exécuter", "OK", "KO", "Bloqué"]
GRAVITES = ["Bloquant", "Majeur", "Mineur"]
ETATS = ["Ouverte", "En correction", "À retester", "Clôturée"]

INTRO = f"""# Cahier de recette — ERP de gestion des commandes AtlasBoissons

Références : [Cahier des charges](03-cahier-des-charges.md) · [Backlog](../backlog/user-stories.md) · [Suivi Excel](../recette/suivi-recette.xlsx)

> Fichier généré par `tools/generate_recette.py`. Le cas est fictif : les tests sont **préparés, pas exécutés**. Les données de test sont des hypothèses.

## 1. Objectif et périmètre

Vérifier que l'ERP répond aux besoins des utilisateurs avant le pilote. Le périmètre est celui du MVP : les **10 stories *Must***, couvertes par **{N} cas de test**. Les stories *Should* et *Could* seront recettées avec leur version.

## 2. Organisation

| Rôle | Responsabilité |
|---|---|
| AMOA | Prépare les cas de test, anime la recette, suit les anomalies et les indicateurs |
| Utilisateurs clés (commercial, magasinier, comptable, responsable) | Exécutent les tests de leur métier |
| DSI ou prestataire | Corrige les anomalies et livre les corrections |
| Direction | Prend la décision de démarrer le pilote (Go / No-Go) |

## 3. Données de test

| Donnée | Valeur |
|---|---|
| Client CLI-001 | Épicerie avec adresse et e-mail renseignés |
| Article EAU-150 | 40 MAD ; 1 000 en stock, dont 100 réservés |
| Article SOD-033 | 60 MAD ; 50 disponibles |
| Seuil d'approbation (RG3) | 20 000 MAD |

Les données sont remises à leur valeur de départ avant chaque cas.

**Point à trancher avec la direction :** RG3 ne précise pas si le seuil est hors taxes ou TTC. Les tests supposent un montant **hors taxes**.

## 4. Cas de test
"""

FIN = """
## 5. Gestion des anomalies

Cycle de vie : **Ouverte → En correction → À retester → Clôturée**. Si le nouveau test échoue, l'anomalie repasse à « Ouverte ».

| Gravité | Définition |
|---|---|
| Bloquant | Le processus ne peut pas continuer, sans contournement |
| Majeur | Fonction dégradée, avec un contournement possible |
| Mineur | Gêne limitée (affichage, libellé) |

## 6. Indicateurs et décision

Le classeur Excel calcule l'avancement, le taux de réussite et le nombre d'anomalies ouvertes par gravité.

Le pilote peut démarrer (**Go**) si tous les cas sont exécutés et OK, et si aucune anomalie bloquante n'est ouverte. Après le pilote, le MVP est accepté selon le [cahier des charges](03-cahier-des-charges.md), section 7.
"""


def markdown():
    out = [INTRO]
    for epic in (E1, E2, E3):
        out.append(f"### {epic}\n")
        out.append("| ID | Story | Cas de test | Prérequis | Étapes | Résultat attendu | Criticité |")
        out.append("|---|---|---|---|---|---|---|")
        for i, c in enumerate(CAS, 1):
            if c[2] == epic:
                out.append(f"| CT{i:02d} | {c[0]}-{c[1]} | {c[4]} | {c[5]} | {c[6]} | {c[7]} | {c[8]} |")
        out.append("")
    text = "\n".join(out) + FIN
    (ROOT / "docs/05-cahier-de-recette.md").write_text(text, encoding="utf-8", newline="\n")


def excel():
    path = ROOT / "recette/suivi-recette.xlsx"
    path.parent.mkdir(exist_ok=True)
    wb = xlsxwriter.Workbook(str(path))
    wb.formats[0].set_font_name("Arial")
    wb.formats[0].set_font_size(10)

    def f(**k):
        return wb.add_format({"font_name": "Arial", "font_size": 10, "valign": "top", **k})

    grid = {"border": 1, "border_color": "#D0D0D0"}
    edit = {"bg_color": "#FFF9DB", "font_color": "#0000FF", **grid}
    txt, bold = f(text_wrap=True, **grid), f(bold=True)
    head = f(bold=True, font_color="white", bg_color="#1F4E79", text_wrap=True, border=1)
    inp, dat = f(text_wrap=True, **edit), f(num_format="dd/mm/yyyy", **edit)
    num, pct = f(num_format="0", **grid), f(num_format="0%", **grid)
    title = f(bold=True, font_size=14, font_color="#1F4E79")
    green = wb.add_format({"bg_color": "#D9F2E3", "font_color": "#14633A"})
    red = wb.add_format({"bg_color": "#FADBD8", "font_color": "#922B21"})
    orange = wb.add_format({"bg_color": "#FDEBD0", "font_color": "#935116"})

    k, t, a, m = (wb.add_worksheet(n) for n in ("Indicateurs", "Cas de test", "Anomalies", "Mode d'emploi"))
    for w in (k, t, a, m):
        w.hide_gridlines(2)
        w.set_landscape()
        w.set_paper(9)
        w.fit_to_pages(1, 0)

    # Cas de test
    cols = [("ID", 7), ("Épic", 20), ("Story", 8), ("Critère", 8), ("Acteur", 13), ("Cas de test", 28),
            ("Prérequis", 30), ("Étapes", 36), ("Résultat attendu", 38), ("Criticité", 11),
            ("Statut", 12), ("Date", 12), ("Testeur", 14), ("N° anomalie", 12)]
    for j, (n, w) in enumerate(cols):
        t.set_column(j, j, w)
        t.write(0, j, n, head)
    for i, c in enumerate(CAS, 1):
        for j, v in enumerate([f"CT{i:02d}", c[2], c[0], c[1], *c[3:]]):
            t.write(i, j, v, txt)
        t.write(i, 10, STATUTS[0], inp)
        t.write_blank(i, 11, None, dat)
        t.write_blank(i, 12, None, inp)
        t.write_blank(i, 13, None, inp)
    t.data_validation(1, 10, N, 10, {"validate": "list", "source": STATUTS})
    for s, fm in (("OK", green), ("KO", red), ("Bloqué", orange)):
        t.conditional_format(1, 10, N, 10, {"type": "cell", "criteria": "==", "value": f'"{s}"', "format": fm})
    t.freeze_panes(1, 1)
    t.autofilter(0, 0, N, len(cols) - 1)
    t.repeat_rows(0)

    # Anomalies
    rows = 100
    acols = [("N°", 8), ("Cas de test", 12), ("Description", 50), ("Gravité", 12), ("État", 15),
             ("Ouverte le", 13), ("Responsable", 18), ("Clôturée le", 13)]
    for j, (n, w) in enumerate(acols):
        a.set_column(j, j, w)
        a.write(0, j, n, head)
        for i in range(1, rows + 1):
            a.write_blank(i, j, None, dat if j in (5, 7) else inp)
    a.data_validation(1, 1, rows, 1, {"validate": "list", "source": f"='Cas de test'!$A$2:$A${N + 1}"})
    a.data_validation(1, 3, rows, 3, {"validate": "list", "source": GRAVITES})
    a.data_validation(1, 4, rows, 4, {"validate": "list", "source": ETATS})
    a.freeze_panes(1, 0)

    # Indicateurs (formules, avec leur valeur initiale)
    st, ep = f"'Cas de test'!$K$2:$K${N + 1}", f"'Cas de test'!$B$2:$B${N + 1}"
    gr, et = f"Anomalies!$D$2:$D${rows + 1}", f"Anomalies!$E$2:$E${rows + 1}"
    k.set_column(0, 0, 34)
    k.set_column(1, 7, 13)
    k.write("A1", "Suivi de la recette – ERP AtlasBoissons (cas fictif)", title)
    k.write("A3", "Décision", head)
    k.write_formula("B3", '=IF(AND(B8=1,B9=1,B14=0),"GO","NO-GO")', f(bold=True, border=1), "NO-GO")
    k.write("A4", "GO si tous les cas sont exécutés et OK, sans anomalie bloquante ouverte.", f(italic=True, font_color="#555555"))
    k.write("A6", "Cas de test prévus", txt)
    k.write_formula("B6", f"=COUNTA('Cas de test'!$A$2:$A${N + 1})", num, N)
    k.write("A7", "Cas exécutés (OK ou KO)", txt)
    k.write_formula("B7", f'=COUNTIF({st},"OK")+COUNTIF({st},"KO")', num, 0)
    k.write("A8", "Avancement", txt)
    k.write_formula("B8", "=IF(B6=0,0,B7/B6)", pct, 0)
    k.write("A9", "Taux de réussite", txt)
    k.write_formula("B9", f'=IF(B7=0,0,COUNTIF({st},"OK")/B7)', pct, 0)
    k.write("A12", "Anomalies non clôturées", bold)
    k.write("A13", "Gravité", head)
    k.write("B13", "Nombre", head)
    for r, g in enumerate(GRAVITES, 14):
        k.write(f"A{r}", g, txt)
        k.write_formula(f"B{r}", f'=COUNTIFS({gr},A{r},{et},"<>Clôturée")', num, 0)
    k.write("A18", "Avancement par épic", bold)
    for j, h in enumerate(["Épic", "Total", *STATUTS, "Avancement"]):
        k.write(18, j, h, head)
    for r, e in enumerate((E1, E2, E3), 20):
        n = sum(c[2] == e for c in CAS)
        k.write(f"A{r}", e, txt)
        k.write_formula(f"B{r}", f"=COUNTIF({ep},A{r})", num, n)
        for col in "CDEF":
            k.write_formula(f"{col}{r}", f"=COUNTIFS({ep},$A{r},{st},{col}$19)", num, n if col == "C" else 0)
        k.write_formula(f"G{r}", f"=IF(B{r}=0,0,(D{r}+E{r})/B{r})", pct, 0)
    k.conditional_format("B3", {"type": "cell", "criteria": "==", "value": '"GO"', "format": green})
    k.conditional_format("B3", {"type": "cell", "criteria": "==", "value": '"NO-GO"', "format": red})

    # Mode d'emploi
    m.set_column(0, 0, 22)
    m.set_column(1, 1, 90)
    m.write("A1", "Mode d'emploi", title)
    aide = [
        ("Cellules jaunes", "Les seules à remplir. Les indicateurs se calculent automatiquement."),
        ("Cas de test", "Après chaque test, choisir le statut, puis saisir la date et le testeur. Si KO, créer une anomalie et reporter son numéro."),
        ("Anomalies", "Une ligne par anomalie, avec sa gravité et son état."),
        ("Exemple d'anomalie", "AN-01 | CT09 | L'alerte n'affiche pas la quantité disponible | Majeur | Ouverte | 15/03/2027 | Prestataire ERP"),
        ("Hypothèses", "Cas fictif : aucun test n'a été exécuté. Seuil de 20 000 MAD hors taxes, prix et stocks : hypothèses de travail (voir docs/05-cahier-de-recette.md)."),
    ]
    for r, (x, y) in enumerate(aide, 2):
        m.write(r, 0, x, f(bold=True, **grid))
        m.write(r, 1, y, txt)
    wb.close()


if __name__ == "__main__":
    markdown()
    excel()
    print(N, "cas de test,", len(STORIES), "stories")
