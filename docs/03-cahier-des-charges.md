# Cahier des charges — Plateforme de prise de commande distributeurs

| | |
|---|---|
| **Version** | 1.0 (brouillon pour validation) |
| **Références** | [Note de cadrage](01-note-de-cadrage.md) · [Processus](02-processus-as-is-to-be.md) · [Backlog](../backlog/user-stories.md) · [UML](04-uml.md) |

## 1. Objet

Définir les besoins fonctionnels et non fonctionnels de la plateforme qui digitalise le processus *commande → livraison → facturation* décrit dans le TO-BE. Le détail des exigences fonctionnelles est porté par les 25 user stories du backlog, priorisées MoSCoW.

## 2. Acteurs et rôles

| Acteur | Description | Canal |
|---|---|---|
| Distributeur (acheteur, valideur) | Client qui commande | Portail web / mobile |
| Commercial terrain | Saisit pour le compte du client | Appli mobile (hors ligne) |
| Gestionnaire ADV | Traite les exceptions et litiges, administre les comptes | Back-office |
| Préparateur | Prépare les commandes | Tablette entrepôt |
| Livreur | Livre et collecte la preuve | Terminal mobile |
| Responsable facturation | Contrôle la facturation et les avoirs | Back-office / ERP |
| Responsable SI | Supervise les interfaces | Outils d'administration |
| Direction | Consulte les indicateurs | Tableau de bord |
| ERP (système externe) | Source de vérité référentiels et comptabilité | API / fichiers |

## 3. Exigences fonctionnelles

Chaque ligne renvoie au backlog (critères d'acceptation dans [user-stories.md](../backlog/user-stories.md)).

| Domaine | Exigence | Stories | MoSCoW |
|---|---|---|---|
| Accès | Authentification sécurisée, comptes, rôles | US-001, US-002 | Must / Should |
| Catalogue | Catalogue avec disponibilité, prix négociés, recherche | US-003, US-004, US-005 | Must / Should |
| Commande | Création, recommande, récurrence, saisie terrain, modification, consignes | US-006 à US-011 | Must à Could |
| Contrôles | Stock, crédit, substitution, confirmation, exceptions | US-012 à US-016 | Must à Could |
| Livraison | Créneaux, picking, suivi statut, e-POD, suivi GPS | US-017 à US-021 | Must à Won't |
| Facturation | Facture automatique, litiges | US-022, US-023 | Must / Should |
| Pilotage | ERP, tableau de bord | US-025, US-024 | Must / Could |

### 3.1 Règles de gestion

| ID | Règle |
|---|---|
| RG1 | Le prix appliqué est celui de la grille du client à la date de commande ; il ne peut être modifié que par l'ADV avec motif tracé. |
| RG2 | Les quantités sont des multiples du conditionnement de vente (colis, palette, fût). |
| RG3 | Une commande est validée automatiquement si : stock disponible sur toutes les lignes, encours + montant ≤ plafond, aucun impayé échu au-delà du seuil. |
| RG4 | Sinon, elle passe en exception avec un motif (rupture, crédit, prix) et un délai de traitement cible. |
| RG5 | Une commande est modifiable/annulable jusqu'au statut « En préparation ». |
| RG6 | Le délai de commande (cut-off) et les créneaux de livraison dépendent de la zone et de la tournée. |
| RG7 | Les consignes sont facturées à la livraison et créditées à la reprise des emballages. |
| RG8 | La facture reflète les quantités réellement livrées ; un écart bloque la facturation jusqu'à traitement. |
| RG9 | Un litige est recevable sous 48 h après livraison. |
| RG10 | Le cycle de vie d'une commande suit les statuts du [diagramme d'états](04-uml.md#4-cycle-de-vie-dune-commande). |

## 4. Exigences non fonctionnelles

| Catégorie | Exigence | Cible (à valider) |
|---|---|---|
| Disponibilité | Portail et API | ≥ 99,5 % hors maintenance planifiée |
| Performance | Temps de réponse des pages | ≤ 2 s au 95e centile |
| Performance | Validation d'une commande | ≤ 2 s |
| Capacité | Utilisateurs simultanés | à dimensionner (hypothèse : 300) |
| Sécurité | Authentification, chiffrement TLS 1.2+, mots de passe hachés, protection OWASP Top 10 | Revue sécurité avant go-live |
| Sécurité | Cloisonnement des données par client | Aucune fuite inter-clients |
| Traçabilité | Journal d'audit des actions sensibles (prix, droits, avoirs) | Conservation 5 ans |
| RGPD | Minimisation, droits d'accès et d'effacement, registre de traitements | Conformité démontrable |
| Résilience | Reprise sur incident | RPO ≤ 1 h, RTO ≤ 4 h |
| Hors ligne | Appli terrain et e-POD | Fonctionnement sans réseau, synchronisation automatique |
| Ergonomie | Portail utilisable sans formation par un acheteur | Commande en ≤ 5 clics pour une recommande |
| Accessibilité | RGAA / WCAG niveau AA visé | Audit avant go-live |
| Compatibilité | Navigateurs récents, mobile Android/iOS | Responsive |
| Maintenabilité | Documentation, tests automatisés, supervision | Couverture de tests sur les règles de gestion |
| Langue | Français (interface), extensible | — |

## 5. Données principales

Entités : Client, Utilisateur, Produit, Conditionnement, Tarif, Commande, LigneCommande, Livraison, PreuveLivraison, Facture, Litige, Avoir, Consigne. Voir le [diagramme de classes](04-uml.md#3-modèle-de-données-conceptuel).

Propriétaires de la donnée : produits et prix → direction commerciale ; clients et plafonds → finance ; stocks → logistique.

## 6. Interfaces

| Interface | Sens | Contenu | Fréquence / mode |
|---|---|---|---|
| ERP → Plateforme | entrant | Clients, produits, tarifs, stocks, plafonds | Stocks ≤ 15 min, autres quotidien |
| Plateforme → ERP | sortant | Commandes validées, livraisons, avoirs | Temps réel (< 1 min) |
| ERP → Plateforme | entrant | Factures émises, statuts comptables | Temps réel / lot |
| Plateforme → Notifications | sortant | E-mail, SMS | Temps réel |
| Plateforme → Facturation électronique | sortant | Factures structurées | Selon exigence réglementaire |

Exigences d'interface : échanges idempotents, journalisation, rejeu, alerte sur erreur.

## 7. Contraintes

- Conserver l'ERP en place.
- Déploiement progressif (pilote puis vagues) sans interruption du canal téléphone.
- Respect du budget et du calendrier validés en comité de pilotage.
- Hébergement et sécurité conformes à la politique de la DSI.

## 8. Stratégie de recette

| Niveau | Responsable | Contenu |
|---|---|---|
| Tests unitaires et d'intégration | MOE | Règles de gestion, interfaces ERP |
| Recette fonctionnelle | AMOA + référents métier | Scénarios dérivés des critères d'acceptation, un cahier de tests par epic |
| Recette de bout en bout | AMOA | Commande → livraison → facture avec données réelles anonymisées |
| Performance et sécurité | MOE / DSI | Tests de charge, test d'intrusion |
| Pilote (VABF) | Distributeurs pilotes | Vérification en conditions réelles |

Critères de sortie du MVP : 100 % des stories *Must* acceptées, aucune anomalie bloquante ou majeure ouverte, KPI du pilote mesurés.

## 9. Conduite du changement

- Cartographie des impacts par rôle (ADV : de la saisie vers la gestion d'exceptions).
- Formation : ADV, commerciaux, entrepôt, livreurs ; guides courts et vidéos pour les distributeurs.
- Pilote avec distributeurs ambassadeurs, retours intégrés au backlog.
- Support dédié les premières semaines ; maintien temporaire du canal téléphonique.
- Communication : message clé « moins de saisie, plus de service ».

## 10. Livrables attendus

| Livrable | Responsable |
|---|---|
| Plateforme (portail, appli terrain, back-office, interface ERP) | MOE |
| Documentation technique et d'exploitation | MOE |
| Cahiers de tests et PV de recette | AMOA |
| Supports de formation | AMOA |
| Tableau de bord KPI | MOE / AMOA |

## 11. Critères d'acceptation globaux

Le projet est accepté lorsque les stories *Must* sont recettées, les interfaces ERP sont stables sur 4 semaines de pilote, et les KPI du pilote atteignent au moins 70 % de la cible fixée dans la note de cadrage.
