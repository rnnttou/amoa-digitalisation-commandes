# Note de cadrage — Digitalisation de la prise de commande des distributeurs

| | |
|---|---|
| **Projet** | Digitalisation du processus de prise de commande, de la commande à la livraison |
| **Client** | Entreprise de distribution de boissons (cas d'étude) |
| **Rôle** | Assistant à Maîtrise d'Ouvrage (AMOA) |
| **Version** | 1.0 — document de cadrage à valider en comité de lancement |

> **Avertissement.** Les valeurs chiffrées (volumes, délais, taux d'erreur, cibles) sont des **hypothèses de travail** réalistes pour ce secteur. Elles doivent être mesurées sur le terrain pendant la phase de diagnostic (voir §8) avant de devenir des engagements.

---

## 1. Contexte et problématique

L'entreprise distribue des boissons (bières, softs, eaux, spiritueux, fûts) à des distributeurs et professionnels (CHR, supérettes, grossistes). Les commandes arrivent par **téléphone, WhatsApp, e-mail et via les commerciaux terrain**, puis sont **ressaisies à la main** par l'ADV dans l'ERP, imprimées pour l'entrepôt, livrées avec un **bon de livraison papier** et facturées après une **troisième saisie**.

Conséquences observées (à quantifier) :

- erreurs de commande (référence, quantité, conditionnement, prix) ;
- délais de traitement longs entre la demande du client et la confirmation ;
- ruptures et blocages de crédit découverts **après** la prise de commande ;
- litiges de livraison difficiles à prouver, avoirs tardifs ;
- facturation retardée, donc encaissement retardé ;
- charge administrative élevée pour l'ADV, sans valeur ajoutée.

## 2. Objectifs

| # | Objectif | Type |
|---|---|---|
| O1 | Permettre au distributeur de commander en autonomie, 24h/24, avec prix et disponibilités fiables | Service client |
| O2 | Supprimer les ressaisies : une donnée saisie une seule fois, à la source | Efficience |
| O3 | Détecter immédiatement ruptures et dépassements de crédit | Maîtrise du risque |
| O4 | Fiabiliser la livraison avec une preuve électronique et un traitement rapide des écarts | Qualité |
| O5 | Accélérer la facturation et réduire le DSO | Trésorerie |
| O6 | Piloter la performance avec des indicateurs partagés | Gouvernance |

## 3. Périmètre

### Inclus (dans le périmètre)

- Portail web (et responsive mobile) de commande pour les distributeurs.
- Saisie de commande pour les commerciaux terrain (mobile/tablette, hors ligne).
- Contrôles automatiques stock et encours, file d'exceptions ADV.
- Préparation (picking sur tablette) et livraison avec preuve électronique (e-POD).
- Facture automatique et gestion des litiges/avoirs.
- Interface avec l'ERP existant (clients, produits, prix, stocks, commandes, factures).
- Tableau de bord des indicateurs.
- Conduite du changement : formation, support, communication.

### Exclus (hors périmètre de cette version)

- Remplacement ou refonte de l'ERP.
- Optimisation de tournées et suivi GPS temps réel (candidat phase 3, US-021).
- Paiement en ligne et gestion de la trésorerie.
- Gestion des achats fournisseurs et réapprovisionnement de l'entrepôt.
- Marketplace multi-fournisseurs.

### Hypothèses et contraintes

- L'ERP est la **source de vérité** (produits, prix, stocks, comptes clients) et expose des API ou des fichiers d'échange.
- Les distributeurs disposent d'un accès Internet et d'un navigateur/smartphone.
- Conformité RGPD et exigences de facturation électronique applicables.
- Budget et calendrier à valider en comité (voir §7).

## 4. Parties prenantes

| Partie prenante | Rôle dans le projet | Attentes | Influence | Intérêt |
|---|---|---|---|---|
| Direction générale | Sponsor, arbitrage budget | ROI, image, maîtrise du risque | Forte | Fort |
| Direction commerciale | Métier, relais auprès des clients | Plus de ventes, moins de pertes | Forte | Fort |
| ADV | Utilisateur clé, expert métier | Moins de ressaisie, outil fiable | Moyenne | Très fort |
| Commerciaux terrain | Utilisateurs | Outil simple, utilisable hors ligne | Moyenne | Fort |
| Logistique / entrepôt | Utilisateurs | Picking clair, pas de papier | Moyenne | Fort |
| Livreurs | Utilisateurs | Outil rapide, robuste | Faible | Moyen |
| Finance / facturation | Utilisateur, validation règles | Facture juste et rapide, DSO | Moyenne | Fort |
| DSI | Intégration ERP, sécurité, hébergement | Architecture maîtrisée | Forte | Fort |
| Distributeurs (clients) | Utilisateurs finaux | Simplicité, prix et dispo fiables | Forte (indirecte) | Fort |
| Éditeur ERP / intégrateur | Prestataire | Périmètre clair | Moyenne | Moyen |
| AMOA (moi) | Cadrage, spécification, recette, pilotage | Livrables validés | — | — |

**Gouvernance** — Comité de pilotage mensuel (sponsor, directions, DSI) ; comité projet hebdomadaire (AMOA, MOE, référents métier) ; sprints de 2 semaines avec revue de backlog.

## 5. Risques

Cotation : probabilité (P) et impact (I) de 1 à 3 ; criticité = P × I.

| ID | Risque | P | I | Crit. | Parade |
|---|---|---|---|---|---|
| R1 | Résistance au changement (ADV, commerciaux, clients) | 3 | 3 | 9 | Impliquer les référents dès le cadrage, formation, clients pilotes, support de proximité |
| R2 | Qualité des données de référence (produits, prix, clients) | 3 | 3 | 9 | Audit et nettoyage avant MVP, propriétaire de donnée nommé |
| R3 | Complexité de l'intégration ERP (API limitées) | 2 | 3 | 6 | Preuve de concept d'interface au sprint 1, fichiers d'échange en solution de repli |
| R4 | Faible adoption par les distributeurs | 2 | 3 | 6 | Pilote sur un échantillon, incitations, canal téléphone conservé pendant la transition |
| R5 | Dérive du périmètre | 3 | 2 | 6 | Backlog MoSCoW, comité de changement, MVP strict |
| R6 | Réseau instable chez client ou en livraison | 2 | 2 | 4 | Mode hors ligne (US-009, US-020) |
| R7 | Sécurité et conformité RGPD | 1 | 3 | 3 | Revue sécurité, rôles et droits, journalisation |
| R8 | Indisponibilité des référents métier | 2 | 2 | 4 | Planning validé en amont, suppléants désignés |
| R9 | Règles de gestion non documentées (remises, consignes) | 3 | 2 | 6 | Ateliers métier, formalisation dans le cahier des charges |

## 6. Indicateurs de succès

| KPI | Définition | Référence (hypothèse) | Cible à 6 mois | Source |
|---|---|---|---|---|
| Taux d'erreur de commande | Commandes avec erreur / commandes totales | 6 % | ≤ 1,5 % | ERP, litiges |
| Délai de traitement | Réception de la demande → confirmation | 4 h ouvrées | ≤ 5 min (auto) | Plateforme |
| Taux de commandes digitales | Commandes via portail ou appli / total | 0 % | ≥ 70 % | Plateforme |
| Taux de ressaisie | Commandes ressaisies manuellement / total | 100 % | ≤ 15 % | Plateforme |
| Commandes sans intervention (« zero-touch ») | Commandes validées automatiquement | 0 % | ≥ 75 % | Plateforme |
| Délai de traitement d'un litige | Déclaration → avoir | 10 j | ≤ 3 j | Plateforme |
| Délai de facturation | Livraison → facture envoyée | 3 j | ≤ 1 j | ERP |
| Satisfaction client (NPS) | Enquête post-livraison | À mesurer | + 15 points | Enquête |
| Charge ADV de saisie | Heures hebdomadaires de ressaisie | À mesurer | − 60 % | Observation |

**Méthode** — mesurer la référence pendant le diagnostic (échantillon de 4 semaines), figer les cibles en comité de pilotage, suivre mensuellement sur le tableau de bord (US-024).

## 7. Approche et planning prévisionnel

| Phase | Contenu | Durée indicative | Livrables |
|---|---|---|---|
| 0. Cadrage | Note de cadrage, parties prenantes, risques, KPI | 2 semaines | Cette note |
| 1. Diagnostic AS-IS | Ateliers, observation, mesure des irritants et des KPI | 3 semaines | BPMN AS-IS, liste d'irritants |
| 2. Conception TO-BE | Processus cible, règles de gestion, backlog | 3 semaines | BPMN TO-BE, cahier des charges, backlog |
| 3. Réalisation MVP | Sprints (Must) : commande, contrôles, ERP, e-POD, facture | 12 semaines | Incrément recetté |
| 4. Pilote | 10 à 15 distributeurs, 1 zone | 6 semaines | Rapport de pilote, ajustements |
| 5. Déploiement | Généralisation par vagues, formation | 8 semaines | Go-live |
| 6. Consolidation | Releases 2 et 3 (Should/Could), mesure des gains | continu | Revue de bénéfices |

Jalons de décision : validation du cadrage (S2), validation du processus cible (S8), go/no-go pilote (S20), go/no-go déploiement (S26).

## 8. Prochaines étapes

1. Valider cette note en comité de lancement (périmètre, objectifs, gouvernance).
2. Planifier le diagnostic : entretiens ADV, commerciaux, entrepôt, livreurs, finance et 5 à 8 clients.
3. Mesurer les valeurs de référence des KPI.
4. Lancer la preuve de concept d'intégration ERP (R3).
5. Affiner et estimer le backlog avec l'équipe de réalisation.
