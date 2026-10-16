# Note de cadrage — Digitalisation de la prise de commande chez AtlasBoissons

| | |
|---|---|
| **Projet** | Digitalisation du processus de la commande client à la facture |
| **Entreprise (fictive)** | AtlasBoissons, distributeur de boissons (eaux, sodas, jus), Casablanca |
| **Rôle** | Assistant à Maîtrise d'Ouvrage (AMOA) |
| **Version** | 1.0 |

> Les chiffres de ce document sont des **hypothèses de travail** pour un cas fictif. Ils seraient mesurés pendant le diagnostic dans un vrai projet.

## 1. Contexte et problématique

AtlasBoissons compte 3 commerciaux, 1 entrepôt et environ 150 clients (épiceries, cafés, supérettes). Aujourd'hui, les clients commandent par téléphone ou WhatsApp. Le commercial note la commande dans un fichier Excel, le magasinier vérifie le stock à la main, puis la comptabilité ressaisit la commande pour établir la facture.

**Problèmes constatés :** ressaisies multiples, erreurs de quantités, ruptures découvertes trop tard, factures en retard et aucune visibilité sur l'état d'une commande.

## 2. Objectifs

| # | Objectif |
|---|---|
| O1 | Réduire les erreurs de commande |
| O2 | Supprimer les ressaisies : une commande saisie une seule fois |
| O3 | Livrer plus vite, en détectant les ruptures dès la saisie |
| O4 | Facturer plus vite et automatiquement après la livraison |
| O5 | Suivre l'état de chaque commande |

## 3. Périmètre

| Inclus | Exclu |
|---|---|
| De la réception de la commande jusqu'à la facture : saisie, contrôle du stock, bon de livraison, validation de livraison, facture, suivi, tableau de bord | Achats fournisseurs, paie, production |

Solution cible : un **ERP** (ou module de gestion commerciale) utilisé sur poste et sur tablette, qui remplace Excel.

## 4. Parties prenantes

| Partie prenante | Rôle | Attente principale | Influence |
|---|---|---|---|
| Direction | Sponsor, arbitre budget et priorités | Gains mesurables, maîtrise des coûts | Forte |
| Commerciaux (3) | Saisissent les commandes | Outil simple, utilisable sur tablette | Moyenne |
| Magasinier | Prépare et valide les livraisons | Bon de livraison clair, stock fiable | Moyenne |
| Comptable | Contrôle et envoie les factures | Factures justes, sans ressaisie | Moyenne |
| Clients (~150) | Passent commande, reçoivent livraison et facture | Livraison fiable, réponses rapides | Forte (indirecte) |
| DSI ou prestataire | Paramètre, installe et maintient l'ERP | Périmètre clair, données propres | Forte |

## 5. Risques

| ID | Risque | Probabilité | Impact | Parade |
|---|---|---|---|---|
| R1 | Résistance au changement (habitude d'Excel et du téléphone) | Élevée | Élevé | Impliquer les commerciaux dès la conception, démonstrations, référent interne |
| R2 | Qualité des données Excel (clients, articles, prix en double ou incomplets) | Élevée | Élevé | Nettoyage et migration contrôlée avant mise en service |
| R3 | Budget dépassé | Moyenne | Élevé | Périmètre limité (MVP), priorisation MoSCoW, suivi mensuel |
| R4 | Formation insuffisante des utilisateurs | Moyenne | Moyen | Sessions courtes par métier, guide, support les 4 premières semaines |
| R5 | Stock ERP faux au démarrage | Moyenne | Élevé | Inventaire physique avant la bascule |

## 6. Indicateurs de succès

| Indicateur | Situation actuelle (hypothèse) | Cible à 6 mois |
|---|---|---|
| Taux d'erreurs de commande | 8 % | ≤ 2 % |
| Délai commande → livraison | 48 h | ≤ 24 h |
| Délai livraison → facture | 5 jours | ≤ 1 jour |
| Ruptures découvertes après prise de commande | 12 par mois | ≤ 3 par mois |
| Commandes saisies une seule fois | 0 % | 100 % |

## 7. Planning indicatif

| Phase | Durée |
|---|---|
| Cadrage et diagnostic | 3 semaines |
| Choix de la solution et paramétrage | 6 semaines |
| Migration des données et recette | 4 semaines |
| Formation et pilote (1 commercial) | 3 semaines |
| Déploiement complet et suivi | 4 semaines |

Documents liés : [Processus AS-IS / TO-BE](02-processus-as-is-to-be.md) · [Cahier des charges](03-cahier-des-charges.md) · [Backlog](../backlog/user-stories.md)
