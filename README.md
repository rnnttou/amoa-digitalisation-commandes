# AMOA — Digitalisation du processus de prise de commande des distributeurs

Projet d'assistance à maîtrise d'ouvrage pour une entreprise de distribution de boissons : passer d'une prise de commande manuelle (téléphone, WhatsApp, e-mail, triple saisie, BL papier) à un processus digital de bout en bout.

**Outils** : BPMN 2.0 (Camunda Modeler / Bizagi), Jira, UML (Mermaid).

> Les chiffres (volumes, KPI, délais) sont des hypothèses de travail à valider par la mesure sur le terrain.

## Livrables

| # | Livrable | Fichier |
|---|---|---|
| 1 | Note de cadrage : contexte, périmètre, parties prenantes, risques, KPI, planning | [docs/01-note-de-cadrage.md](docs/01-note-de-cadrage.md) |
| 2 | Modélisation AS-IS / TO-BE, irritants, traçabilité | [docs/02-processus-as-is-to-be.md](docs/02-processus-as-is-to-be.md) |
| 2b | Modèles BPMN 2.0 | [bpmn/as-is.bpmn](bpmn/as-is.bpmn) · [bpmn/to-be.bpmn](bpmn/to-be.bpmn) |
| 3 | Cahier des charges | [docs/03-cahier-des-charges.md](docs/03-cahier-des-charges.md) |
| 3b | Diagrammes UML | [docs/04-uml.md](docs/04-uml.md) |
| 4 | Backlog : 25 user stories MoSCoW avec critères d'acceptation | [backlog/user-stories.md](backlog/user-stories.md) |
| 4b | Import Jira (7 epics + 25 stories) | [backlog/jira-import.csv](backlog/jira-import.csv) |

## Synthèse du backlog

| MoSCoW | Stories | Release |
|---|---|---|
| Must | 13 | MVP |
| Should | 8 | Release 2 |
| Could | 3 | Release 3 |
| Won't | 1 | Hors périmètre |

## Utilisation

- **BPMN** : ouvrir les fichiers `.bpmn` dans Camunda Modeler (File > Open). Dans Bizagi : Fichier > Importer > BPMN. Les irritants et gains sont dans le champ *Documentation* de chaque tâche.
- **Jira** : Paramètres > Système > Import externe > CSV, choisir `backlog/jira-import.csv` (encodage UTF-8, séparateur virgule). Mapper `Issue Id` → *Issue Id*, `Parent` → *Parent*, `Story Points` → *Story point estimate*, `Labels` → *Labels*.
- **Régénérer** les BPMN et le backlog après modification de la source : `py tools/generate.py` (Python 3, sans dépendance).

## Structure

```
docs/       note de cadrage, processus, cahier des charges, UML
bpmn/       as-is.bpmn, to-be.bpmn
backlog/    user-stories.md, jira-import.csv (générés)
tools/      generate.py (source unique du BPMN et du backlog)
```
