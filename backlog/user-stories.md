# Backlog produit — 25 user stories (MoSCoW)

> Fichier généré par `tools/generate.py`. Ne pas éditer à la main : modifier la source puis régénérer.

## Synthèse de priorisation

| MoSCoW | Stories | Points | Release |
|---|---|---|---|
| Must | 13 | 68 | MVP |
| Should | 8 | 39 | Release-2 |
| Could | 3 | 15 | Release-3 |
| Won't | 1 | 8 | Hors-perimetre |
| **Total** | **25** | **130** | |

**Règle de priorisation** — *Must* : sans elle, le processus cible ne fonctionne pas (MVP) ; *Should* : forte valeur, contournement possible ; *Could* : confort, si capacité ; *Won't* : exclu de cette version, tracé pour la suite.

**Estimation** — points de complexité relative (suite de Fibonacci), à recalibrer avec l'équipe lors du premier raffinement.

## Vue d'ensemble

| ID | Epic | Story | MoSCoW | Pts |
|---|---|---|---|---|
| US-001 | E1 | Se connecter de façon sécurisée | Must | 3 |
| US-002 | E1 | Gérer les comptes clients et les droits | Should | 5 |
| US-003 | E2 | Consulter le catalogue avec disponibilité | Must | 5 |
| US-004 | E2 | Afficher mes prix négociés et promotions | Must | 5 |
| US-005 | E2 | Rechercher et filtrer le catalogue | Should | 3 |
| US-006 | E3 | Créer une commande en ligne | Must | 8 |
| US-007 | E3 | Recommander depuis l'historique | Must | 3 |
| US-008 | E3 | Programmer des commandes récurrentes | Could | 5 |
| US-009 | E3 | Saisir une commande pour un client depuis le terrain | Should | 8 |
| US-010 | E3 | Modifier ou annuler une commande avant préparation | Should | 3 |
| US-011 | E3 | Gérer les consignes et emballages | Should | 5 |
| US-012 | E4 | Contrôler automatiquement le stock à la validation | Must | 5 |
| US-013 | E4 | Contrôler automatiquement l'encours et le plafond de crédit | Must | 5 |
| US-014 | E4 | Proposer substitution ou livraison partielle | Could | 5 |
| US-015 | E4 | Confirmer automatiquement et notifier | Must | 3 |
| US-016 | E4 | Traiter les exceptions dans une file dédiée | Should | 5 |
| US-017 | E5 | Planifier le créneau de livraison | Should | 5 |
| US-018 | E5 | Préparer via liste de picking sur tablette | Must | 5 |
| US-019 | E5 | Suivre le statut de ma commande | Must | 3 |
| US-020 | E5 | Collecter une preuve de livraison électronique | Must | 5 |
| US-021 | E5 | Suivre la position du livreur et l'heure d'arrivée | Won't | 8 |
| US-022 | E6 | Générer automatiquement la facture | Must | 5 |
| US-023 | E6 | Déclarer et suivre un litige | Should | 5 |
| US-024 | E7 | Suivre les indicateurs sur un tableau de bord | Could | 5 |
| US-025 | E7 | Intégrer le portail à l'ERP | Must | 13 |

## E1 — Accès et comptes

_Authentification, comptes clients et habilitations._

### US-001 — Se connecter de façon sécurisée

**Priorité :** Must · **Points :** 3 · **Release :** MVP

> En tant que **distributeur (client)**, je veux **me connecter au portail avec mon identifiant et mon mot de passe** afin de **accéder à mes données de commande en toute sécurité**.

**Critères d'acceptation**

1. Étant donné un compte actif, quand je saisis des identifiants valides, alors j'accède à mon espace en moins de 3 s.
2. Quand je saisis 5 fois un mot de passe erroné, alors le compte est verrouillé 15 min et je suis notifié par e-mail.
3. Quand je demande la réinitialisation, alors je reçois un lien valable 1 h à usage unique.

### US-002 — Gérer les comptes clients et les droits

**Priorité :** Should · **Points :** 5 · **Release :** Release-2

> En tant que **gestionnaire ADV**, je veux **créer des comptes clients et attribuer des rôles (acheteur, valideur, lecture seule)** afin de **que chaque utilisateur n'accède qu'aux actions autorisées**.

**Critères d'acceptation**

1. Étant donné un client, quand je crée un utilisateur avec le rôle « acheteur », alors il peut créer mais pas valider une commande au-dessus du seuil défini.
2. Quand je désactive un compte, alors ses sessions sont fermées immédiatement.
3. Chaque modification de droits est journalisée (qui, quand, quoi).

## E2 — Catalogue et tarifs

_Consultation du catalogue, prix négociés, recherche._

### US-003 — Consulter le catalogue avec disponibilité

**Priorité :** Must · **Points :** 5 · **Release :** MVP

> En tant que **distributeur (client)**, je veux **consulter le catalogue produits avec le statut de disponibilité (en stock, limité, rupture)** afin de **choisir des produits que je pourrai effectivement recevoir**.

**Critères d'acceptation**

1. Quand j'ouvre le catalogue, alors chaque produit affiche photo, référence, format/conditionnement et disponibilité.
2. La disponibilité est synchronisée avec l'ERP avec un décalage maximal de 15 min.
3. Un produit en rupture est affiché mais non ajoutable au panier (ou avec avertissement selon paramétrage).

### US-004 — Afficher mes prix négociés et promotions

**Priorité :** Must · **Points :** 5 · **Release :** MVP

> En tant que **distributeur (client)**, je veux **voir mes prix nets, remises et promotions en cours** afin de **connaître le montant exact de ma commande avant validation**.

**Critères d'acceptation**

1. Étant donné un client avec grille tarifaire spécifique, alors le prix affiché est celui de sa grille, identique à celui facturé.
2. Une promotion active affiche sa date de fin et s'applique automatiquement au panier.
3. Aucun prix d'un autre client n'est jamais visible.

### US-005 — Rechercher et filtrer le catalogue

**Priorité :** Should · **Points :** 3 · **Release :** Release-2

> En tant que **distributeur (client)**, je veux **rechercher par mot-clé, référence, marque, famille et format** afin de **retrouver un produit en moins de 10 secondes**.

**Critères d'acceptation**

1. Quand je saisis 3 caractères, alors des suggestions apparaissent en moins de 1 s.
2. Je peux combiner au moins 3 filtres (marque, famille, format).
3. Une recherche sans résultat propose des produits proches ou l'historique d'achat.

## E3 — Prise de commande

_Création, modification et réutilisation des commandes (portail et terrain)._

### US-006 — Créer une commande en ligne

**Priorité :** Must · **Points :** 8 · **Release :** MVP

> En tant que **distributeur (client)**, je veux **composer un panier, choisir la date de livraison souhaitée et valider ma commande** afin de **passer commande 24h/24 sans appeler ni envoyer d'e-mail**.

**Critères d'acceptation**

1. Quand j'ajoute des produits, alors les quantités sont contrôlées par multiples de conditionnement (ex. colis de 6, palette).
2. Quand je valide, alors un numéro de commande unique est généré et la commande est enregistrée en moins de 2 s.
3. Le panier est sauvegardé automatiquement si je quitte la page.
4. Une commande passée hors horaires est prise en compte avec la date de livraison la plus proche possible.

### US-007 — Recommander depuis l'historique

**Priorité :** Must · **Points :** 3 · **Release :** MVP

> En tant que **distributeur (client)**, je veux **dupliquer une commande précédente en un clic** afin de **gagner du temps sur mes commandes récurrentes**.

**Critères d'acceptation**

1. Quand je clique sur « Recommander », alors le panier est prérempli avec les mêmes lignes.
2. Les produits devenus indisponibles ou dont le prix a changé sont signalés avant validation.
3. L'historique conserve au moins 24 mois de commandes.

### US-008 — Programmer des commandes récurrentes

**Priorité :** Could · **Points :** 5 · **Release :** Release-3

> En tant que **distributeur (client)**, je veux **planifier une commande type à fréquence fixe (hebdomadaire, mensuelle)** afin de **automatiser mes réapprovisionnements réguliers**.

**Critères d'acceptation**

1. Quand je crée un modèle récurrent, alors une commande est générée automatiquement 48 h avant la date de livraison.
2. Je reçois une notification et peux modifier ou annuler la commande jusqu'à J-1 midi.
3. Une commande récurrente est soumise aux mêmes contrôles stock et crédit.

### US-009 — Saisir une commande pour un client depuis le terrain

**Priorité :** Should · **Points :** 8 · **Release :** Release-2

> En tant que **commercial terrain**, je veux **saisir une commande sur tablette/mobile chez le client, y compris hors connexion** afin de **supprimer le carnet papier et la ressaisie par l'ADV**.

**Critères d'acceptation**

1. Étant donné une absence de réseau, quand je saisis une commande, alors elle est stockée localement et synchronisée dès le retour de la connexion.
2. La commande saisie suit le même flux de contrôle que celle du portail.
3. Le client reçoit une confirmation par e-mail/SMS.

### US-010 — Modifier ou annuler une commande avant préparation

**Priorité :** Should · **Points :** 3 · **Release :** Release-2

> En tant que **distributeur (client)**, je veux **modifier ou annuler ma commande tant qu'elle n'est pas en préparation** afin de **corriger une erreur sans appeler l'ADV**.

**Critères d'acceptation**

1. Étant donné une commande au statut « Confirmée », quand je la modifie, alors les contrôles stock/crédit sont rejoués.
2. Étant donné une commande « En préparation », alors la modification est refusée avec un message expliquant la marche à suivre.
3. Chaque modification est historisée et notifiée à l'entrepôt.

### US-011 — Gérer les consignes et emballages

**Priorité :** Should · **Points :** 5 · **Release :** Release-2

> En tant que **distributeur (client)**, je veux **voir et déclarer les consignes (fûts, casiers, palettes) à reprendre avec ma commande** afin de **que ma comptabilité de consignes soit juste**.

**Critères d'acceptation**

1. Le panier affiche le montant de consigne par ligne et en total.
2. Je peux déclarer des emballages vides à reprendre à la livraison.
3. Le solde de consignes du client est consultable et rapproché de la facture.

## E4 — Contrôles et validation

_Contrôle stock/crédit, confirmation et gestion des exceptions._

### US-012 — Contrôler automatiquement le stock à la validation

**Priorité :** Must · **Points :** 5 · **Release :** MVP

> En tant que **gestionnaire ADV**, je veux **que le système vérifie le stock disponible dès la validation de la commande** afin de **ne plus découvrir les ruptures après coup**.

**Critères d'acceptation**

1. Quand le client valide, alors le stock est interrogé en temps réel et les quantités sont réservées pour les lignes disponibles.
2. Une ligne en rupture déclenche un statut d'exception sans bloquer le reste de la commande.
3. La réservation expire si la commande n'est pas confirmée sous 30 min.

### US-013 — Contrôler automatiquement l'encours et le plafond de crédit

**Priorité :** Must · **Points :** 5 · **Release :** MVP

> En tant que **gestionnaire ADV**, je veux **que le système compare le montant de la commande à l'encours et au plafond autorisé** afin de **limiter le risque d'impayé sans traitement manuel systématique**.

**Critères d'acceptation**

1. Quand encours + commande ≤ plafond et sans impayé échu, alors la commande est validée automatiquement.
2. Dans le cas contraire, la commande passe en « En attente de validation ADV » avec le motif.
3. Le client voit un message clair sans détail sensible sur son encours.

### US-014 — Proposer substitution ou livraison partielle

**Priorité :** Could · **Points :** 5 · **Release :** Release-3

> En tant que **distributeur (client)**, je veux **recevoir une proposition de produit de substitution ou de livraison partielle en cas de rupture** afin de **ne pas perdre ma commande entière**.

**Critères d'acceptation**

1. Quand une ligne est en rupture, alors le portail propose jusqu'à 3 substituts paramétrés ou une livraison partielle.
2. Je peux accepter/refuser chaque proposition en ligne ; sans réponse sous 4 h ouvrées, l'ADV est alertée.
3. Mon choix met à jour la commande et le prix.

### US-015 — Confirmer automatiquement et notifier

**Priorité :** Must · **Points :** 3 · **Release :** MVP

> En tant que **distributeur (client)**, je veux **recevoir immédiatement une confirmation de ma commande par e-mail ou SMS** afin de **avoir la certitude que ma commande est prise en compte**.

**Critères d'acceptation**

1. Quand la commande est validée, alors une confirmation contenant n°, lignes, montant et date de livraison est envoyée en moins de 1 min.
2. Les canaux de notification sont paramétrables par client.
3. Un échec d'envoi est journalisé et réessayé 3 fois.

### US-016 — Traiter les exceptions dans une file dédiée

**Priorité :** Should · **Points :** 5 · **Release :** Release-2

> En tant que **gestionnaire ADV**, je veux **disposer d'une file des commandes en exception (rupture, crédit, prix) triée par urgence** afin de **me concentrer uniquement sur les cas nécessitant mon arbitrage**.

**Critères d'acceptation**

1. La file affiche motif, client, montant, ancienneté et date de livraison demandée.
2. Je peux valider, refuser ou modifier la commande avec commentaire ; le client est notifié.
3. Une exception non traitée après 2 h ouvrées déclenche une alerte au responsable ADV.

## E5 — Préparation et livraison

_Planification, picking, suivi et preuve de livraison._

### US-017 — Planifier le créneau de livraison

**Priorité :** Should · **Points :** 5 · **Release :** Release-2

> En tant que **distributeur (client)**, je veux **choisir parmi les créneaux de livraison disponibles pour ma tournée** afin de **recevoir ma livraison quand je peux la réceptionner**.

**Critères d'acceptation**

1. Les créneaux proposés tiennent compte de la tournée du secteur et de la capacité du jour.
2. Un créneau est réservé à la validation de la commande.
3. Le délai minimum de commande (cut-off) est paramétrable par zone.

### US-018 — Préparer via liste de picking sur tablette

**Priorité :** Must · **Points :** 5 · **Release :** MVP

> En tant que **préparateur d'entrepôt**, je veux **recevoir la liste de picking sur tablette, ordonnée par emplacement, et la valider ligne à ligne** afin de **préparer plus vite et sans papier**.

**Critères d'acceptation**

1. Quand une commande est confirmée, alors elle apparaît dans la file de préparation du jour.
2. Je scanne le code produit pour valider une ligne ; une quantité différente exige un motif.
3. À la clôture, le statut passe à « Prête à expédier » et le client est notifié.

### US-019 — Suivre le statut de ma commande

**Priorité :** Must · **Points :** 3 · **Release :** MVP

> En tant que **distributeur (client)**, je veux **consulter à tout moment le statut de ma commande (confirmée, en préparation, en livraison, livrée)** afin de **ne plus appeler pour savoir où elle en est**.

**Critères d'acceptation**

1. Chaque changement de statut est horodaté et visible dans le détail de la commande.
2. Le statut est mis à jour en moins de 1 min après l'action de l'entrepôt ou du livreur.
3. Je peux filtrer mes commandes par statut et période.

### US-020 — Collecter une preuve de livraison électronique

**Priorité :** Must · **Points :** 5 · **Release :** MVP

> En tant que **livreur**, je veux **faire signer le client sur mon terminal, prendre une photo et saisir les écarts sur place** afin de **supprimer le BL papier et sécuriser la livraison**.

**Critères d'acceptation**

1. Quand je finalise la livraison, alors signature, nom du signataire, horodatage et position sont enregistrés.
2. Je peux déclarer un écart (quantité, casse, refus) par ligne avec photo.
3. Le BL numérique est accessible au client et à l'ADV immédiatement et fonctionne hors ligne.

### US-021 — Suivre la position du livreur et l'heure d'arrivée

**Priorité :** Won't · **Points :** 8 · **Release :** Hors-perimetre

> En tant que **distributeur (client)**, je veux **voir la position du livreur et l'heure d'arrivée estimée** afin de **préparer la réception de ma livraison**.

**Critères d'acceptation**

1. L'ETA est recalculée toutes les 5 min.
2. Le suivi n'est visible que pendant la tournée du client.
3. (Hors périmètre de la première version, à réévaluer après la phase 2.)

## E6 — Facturation et litiges

_Facture automatique et traitement des écarts._

### US-022 — Générer automatiquement la facture

**Priorité :** Must · **Points :** 5 · **Release :** MVP

> En tant que **responsable facturation**, je veux **que la facture soit générée et envoyée automatiquement dès la livraison confirmée** afin de **réduire les délais de facturation et les erreurs de saisie**.

**Critères d'acceptation**

1. Quand l'e-POD est finalisée, alors la facture est générée avec les quantités réellement livrées et les prix de la commande.
2. La facture est envoyée au client en PDF (et structurée selon exigence réglementaire) et archivée.
3. Les commandes avec écart restent en attente jusqu'à traitement de l'écart.

### US-023 — Déclarer et suivre un litige

**Priorité :** Should · **Points :** 5 · **Release :** Release-2

> En tant que **distributeur (client)**, je veux **déclarer un écart ou un produit endommagé depuis le portail, avec photo, et suivre son traitement** afin de **obtenir rapidement un avoir ou un remplacement**.

**Critères d'acceptation**

1. Je peux ouvrir un litige sur une commande livrée dans un délai de 48 h avec motif et pièce jointe.
2. L'ADV voit le litige dans sa file et peut décider avoir, remplacement ou rejet ; je suis notifié.
3. Un avoir validé est généré automatiquement et rattaché à la facture.

## E7 — Pilotage et intégration

_Interface ERP et tableau de bord des indicateurs._

### US-024 — Suivre les indicateurs sur un tableau de bord

**Priorité :** Could · **Points :** 5 · **Release :** Release-3

> En tant que **responsable de projet / direction**, je veux **consulter un tableau de bord (taux d'erreur, délai de traitement, % commandes digitales, commandes en exception)** afin de **piloter les bénéfices de la digitalisation**.

**Critères d'acceptation**

1. Le tableau de bord affiche les KPI définis dans la note de cadrage avec leur valeur de référence (baseline) et leur cible.
2. Les données sont actualisées au moins une fois par jour.
3. Les indicateurs sont filtrables par période, zone et commercial et exportables en CSV.

### US-025 — Intégrer le portail à l'ERP

**Priorité :** Must · **Points :** 13 · **Release :** MVP

> En tant que **responsable SI**, je veux **que le portail échange avec l'ERP (clients, produits, prix, stocks, commandes, factures)** afin de **garantir une donnée unique et supprimer les ressaisies**.

**Critères d'acceptation**

1. Les commandes validées sont transmises à l'ERP en moins de 1 min et un accusé de réception est tracé.
2. Les référentiels (produits, prix, stocks) sont synchronisés selon la fréquence définie (stocks ≤ 15 min).
3. Toute erreur d'échange est journalisée, alerte l'équipe SI et peut être rejouée sans doublon (idempotence).
