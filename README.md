# Digitalisation de la prise de commande des distributeurs — AtlasBoissons

Projet d'AMOA sur un cas fictif : **AtlasBoissons**, distributeur de boissons à Casablanca (3 commerciaux, 1 entrepôt, ~150 clients). On passe d'une prise de commande par téléphone, WhatsApp et Excel (avec ressaisies) à un processus géré dans un ERP.

**Outils :** BPMN 2.0 (Camunda Modeler / Bizagi), Jira, UML.

> Les chiffres (KPI, délais, seuils) sont des hypothèses de travail pour un cas d'étude.

## Livrables

| # | Livrable | Fichier |
|---|---|---|
| 1 | Note de cadrage (contexte, objectifs, périmètre, parties prenantes, risques, indicateurs) | [docs/01-note-de-cadrage.md](docs/01-note-de-cadrage.md) |
| 2 | Processus AS-IS / TO-BE en BPMN, avec irritants | [docs/02-processus-as-is-to-be.md](docs/02-processus-as-is-to-be.md) |
| 2b | Fichiers BPMN 2.0 et exports PNG/SVG | [bpmn/](bpmn/) |
| 3 | Cahier des charges fonctionnel (BF01 à BF09) | [docs/03-cahier-des-charges.md](docs/03-cahier-des-charges.md) |
| 3b | Diagrammes UML | [docs/04-uml.md](docs/04-uml.md) |
| 4 | Backlog : 16 user stories MoSCoW avec critères d'acceptation | [backlog/user-stories.md](backlog/user-stories.md) |
| 4b | Import Jira (3 épics + 16 stories) | [backlog/jira-import.csv](backlog/jira-import.csv) |

## Aperçu

**AS-IS** — client externe et 3 couloirs, irritants annotés en rouge :

![AS-IS](bpmn/img/as-is.png)

**TO-BE** — ajout des couloirs ERP (tâches automatisées) et Responsable (approbation des commandes importantes) :

![TO-BE](bpmn/img/to-be.png)

## Backlog

| MoSCoW | Stories |
|---|---|
| Must | 10 |
| Should | 3 |
| Could | 2 |
| Won't | 1 |

Épics : *Gestion des commandes*, *Livraison et stock*, *Facturation et suivi*.

## Utilisation

- **BPMN** : ouvrir `bpmn/*.bpmn` dans Camunda Modeler (File > Open) ou l'importer dans Bizagi.
- **Jira** : Paramètres > Système > Import externe > CSV avec `backlog/jira-import.csv` (UTF-8, virgule). Mapper `Issue Id`, `Issue Type`, `Summary`, `Description`, `Priority`, `Labels`, `Story Points` et `Parent`.
- **Régénérer** BPMN, images et backlog : `py tools/generate.py` (Python 3, sans dépendance).

## Structure

```
docs/       note de cadrage, processus, cahier des charges, UML
bpmn/       as-is.bpmn, to-be.bpmn, img/ (PNG + SVG)
backlog/    user-stories.md, jira-import.csv (générés)
tools/      generate.py (source unique des BPMN et du backlog)
```
