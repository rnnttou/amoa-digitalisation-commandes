# Modélisation des processus — AS-IS / TO-BE (BPMN 2.0)

Modèles à ouvrir dans **Camunda Modeler** (ou Bizagi Modeler via import BPMN) :

- [`bpmn/as-is.bpmn`](../bpmn/as-is.bpmn) — situation actuelle
- [`bpmn/to-be.bpmn`](../bpmn/to-be.bpmn) — processus cible

Chaque tâche porte dans son champ *Documentation* l'irritant (AS-IS) ou le gain (TO-BE) associé.

## 1. Processus AS-IS : de la prise de commande à la facturation

Couloirs : Distributeur · Commercial terrain · ADV · Entrepôt · Livreur · Facturation.

```mermaid
flowchart LR
  A([Besoin client]) --> B[Passer commande<br/>tél. / WhatsApp / e-mail]
  B --> C[Noter sur carnet / Excel]
  C --> D[ADV : ressaisir dans l'ERP]
  D --> E{Stock et encours OK ?}
  E -- Non --> F[Rappeler le client]
  F --> C
  E -- Oui --> G[Préparer sur bon papier]
  G --> H[Livrer, BL papier signé]
  H --> I{Écart / litige ?}
  I -- Oui --> J[Traiter le litige]
  I -- Non --> K[Saisir la facture]
  J --> K
  K --> L([Commande facturée])
```

*(Aperçu simplifié ; le détail par couloir est dans le fichier BPMN.)*

## 2. Irritants identifiés

| # | Étape | Irritant | Conséquence | Cause racine |
|---|---|---|---|---|
| I1 | Prise de commande | Canaux multiples non structurés (tél., WhatsApp, e-mail) | Commandes perdues, informations incomplètes | Aucun point d'entrée unique |
| I2 | Prise de commande | Pas de catalogue ni de prix visibles pour le client | Erreurs de référence et de prix, appels | Information détenue par l'ADV |
| I3 | Saisie | **Ressaisie** carnet → ERP (2e saisie) | Erreurs de quantité/référence, délai de 2 à 24 h | Pas d'intégration entre terrain et ERP |
| I4 | Contrôle | Stock et encours vérifiés **après** la commande | Rappels client, ventes perdues | Contrôle manuel tardif |
| I5 | Arbitrage | Allers-retours téléphoniques | Délai de confirmation allongé | Aucune file d'exceptions |
| I6 | Préparation | Bon papier imprimé, modifications ressaisies | Erreurs de picking, temps perdu | Pas de support numérique en entrepôt |
| I7 | Livraison | BL papier perdu ou illisible | Litiges indéfendables | Pas de preuve horodatée |
| I8 | Litige | Détection tardive, traitement par e-mail | Avoirs tardifs, insatisfaction | Écarts non saisis à la livraison |
| I9 | Facturation | **3e saisie** à partir du BL papier | Retard de facture, DSO allongé, erreurs | Facture non déclenchée par la livraison |
| I10 | Pilotage | Aucune mesure fiable des délais et erreurs | Décisions à l'aveugle | Pas de traçabilité de bout en bout |

## 3. Processus TO-BE

Couloirs : Distributeur (portail/app) · Plateforme + ERP (automatique) · ADV (exceptions) · Entrepôt · Livreur.

```mermaid
flowchart LR
  A([Besoin client]) --> B[Créer la commande<br/>sur le portail]
  B --> C[Contrôle auto :<br/>stock, encours, prix]
  C --> D{Contrôles OK ?}
  D -- Oui --> H[Confirmation + envoi ERP]
  D -- Non --> E[ADV : traiter l'exception]
  E --> F[Client : valider la proposition]
  F --> H
  H --> I[Picking sur tablette]
  I --> J[Livraison + e-POD]
  J --> K{Écart ?}
  K -- Oui --> L[ADV : traiter l'écart / avoir]
  K -- Non --> M[Facture électronique auto]
  L --> M
  M --> N([Commande livrée et facturée])
```

### Principes de conception

1. **Saisie unique à la source** — le client ou le commercial saisit, plus personne ne ressaisit.
2. **Contrôle au plus tôt** — stock, encours et prix vérifiés à la validation.
3. **Gestion par exception** — l'ADV ne traite que les cas hors règles.
4. **Preuve numérique** — e-POD horodatée avec écarts saisis sur place.
5. **Événement déclencheur** — la livraison confirmée déclenche la facture.
6. **Transparence** — statut de commande visible par tous en temps réel.

## 4. Traçabilité irritants → solution → user stories

| Irritant | Solution TO-BE | User stories |
|---|---|---|
| I1, I2 | Portail unique avec catalogue et prix négociés | US-003, US-004, US-005, US-006 |
| I3 | Saisie unique, interface ERP | US-006, US-009, US-025 |
| I4 | Contrôles automatiques à la validation | US-012, US-013 |
| I5 | File d'exceptions et substitutions | US-014, US-016 |
| I6 | Picking tablette | US-018 |
| I7 | e-POD | US-020 |
| I8 | Litige en ligne | US-023 |
| I9 | Facture automatique | US-022 |
| I10 | Statuts et tableau de bord | US-019, US-024 |

## 5. Gains attendus (hypothèses à valider)

| Dimension | AS-IS | TO-BE |
|---|---|---|
| Nombre de saisies par commande | 3 | 1 |
| Délai de confirmation | ~4 h ouvrées | quelques minutes (automatique) |
| Détection ruptures/crédit | après la commande | à la validation |
| Preuve de livraison | papier | électronique horodatée |
| Délai de facturation | ~3 jours | < 1 jour |
