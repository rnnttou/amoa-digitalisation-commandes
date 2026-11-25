# Backlog produit — AtlasBoissons (16 user stories, MoSCoW)

> Fichier généré par `tools/generate.py`. Pour modifier une story, éditer la source puis relancer le script.

## Synthèse de priorisation

| MoSCoW (label Jira) | Stories | Points | Release |
|---|---|---|---|
| Must | 10 | 40 | MVP |
| Should | 3 | 13 | Release-2 |
| Could | 2 | 8 | Release-3 |
| Won't | 1 | 8 | Hors-perimetre |
| **Total** | **16** | **69** | |

**Règle** — *Must* : sans elle, le processus cible ne fonctionne pas (MVP) ; *Should* : forte valeur, contournement possible ; *Could* : confort ; *Won't* : exclu de cette version. Points : estimation relative (Fibonacci), à recalibrer avec l'équipe.

## Vue d'ensemble

| ID | Épic | Story | Besoin | MoSCoW | Pts |
|---|---|---|---|---|---|
| US01 | E1 | Saisir une commande | BF01 | Must | 5 |
| US02 | E1 | Modifier ou annuler une commande | BF01 | Should | 3 |
| US03 | E1 | Consulter la fiche et l'historique d'un client | BF01 | Could | 3 |
| US04 | E1 | Valider les commandes importantes | BF09 | Must | 5 |
| US05 | E2 | Consulter le stock disponible | BF02 | Must | 3 |
| US06 | E2 | Alerter en cas de stock insuffisant | BF03 | Must | 3 |
| US07 | E2 | Proposer une alternative en cas de rupture | BF03 | Should | 5 |
| US08 | E2 | Générer le bon de livraison | BF04 | Must | 5 |
| US09 | E2 | Valider la livraison | BF05 | Must | 5 |
| US10 | E2 | Enregistrer un écart de livraison | BF05 | Must | 3 |
| US11 | E3 | Générer la facture automatiquement | BF06 | Must | 5 |
| US12 | E3 | Contrôler et envoyer la facture | BF06 | Must | 3 |
| US13 | E3 | Suivre l'état d'une commande | BF07 | Must | 3 |
| US14 | E3 | Notifier le client de l'avancement | BF07 | Could | 5 |
| US15 | E3 | Consulter le tableau de bord des ventes | BF08 | Should | 5 |
| US16 | E1 | Passer commande en ligne (portail client) | Hors BF | Won't | 8 |

## Épic E1 — Gestion des commandes

_Saisie, modification, validation et suivi des commandes clients._

### US01 — Saisir une commande (Must)

**Épic :** Gestion des commandes · **Besoin :** BF01 · **Points :** 5 · **Label :** Must

> En tant que **commercial**, je veux **saisir la commande d'un client dans l'ERP** afin de **ne plus la ressaisir ailleurs**.

- **Critère 1** : Étant donné un client existant, quand je sélectionne des articles et des quantités puis valide, alors la commande est enregistrée avec un numéro unique.
- **Critère 2** : Étant donné une commande « Enregistrée » avec un stock suffisant, quand je la confirme, alors elle passe à « Confirmée », ou à « À valider » si son montant dépasse le seuil (RG3).

### US02 — Modifier ou annuler une commande (Should)

**Épic :** Gestion des commandes · **Besoin :** BF01 · **Points :** 3 · **Label :** Should

> En tant que **commercial**, je veux **modifier ou annuler une commande tant qu'elle n'est pas en préparation** afin de **corriger une erreur sans repasser par Excel**.

- **Critère 1** : Étant donné une commande « Enregistrée » ou « Confirmée », quand je change une quantité, alors le total et le stock sont recalculés, le bon de livraison éventuel est annulé et la commande repasse à « Enregistrée ».
- **Critère 2** : Étant donné une commande « En préparation », quand je tente de la modifier, alors le système refuse et affiche le motif.

### US03 — Consulter la fiche et l'historique d'un client (Could)

**Épic :** Gestion des commandes · **Besoin :** BF01 · **Points :** 3 · **Label :** Could

> En tant que **commercial**, je veux **voir la fiche d'un client et ses dernières commandes** afin de **reprendre rapidement une commande habituelle**.

- **Critère 1** : Étant donné un client sélectionné, quand j'ouvre sa fiche, alors je vois ses coordonnées et ses 20 dernières commandes.
- **Critère 2** : Étant donné une ancienne commande, quand je clique sur « Dupliquer », alors un nouveau brouillon est créé avec les mêmes lignes.

### US04 — Valider les commandes importantes (Must)

**Épic :** Gestion des commandes · **Besoin :** BF09 · **Points :** 5 · **Label :** Must

> En tant que **responsable**, je veux **valider les commandes dépassant un montant seuil** afin de **maîtriser les risques commerciaux et financiers**.

- **Critère 1** : Étant donné une commande supérieure au seuil défini, quand le commercial la confirme, alors elle passe en « À valider » et le responsable est notifié.
- **Critère 2** : Étant donné une commande « À valider », quand le responsable l'approuve ou la refuse avec un motif, alors elle passe à « Confirmée » ou « Annulée » et le commercial est informé.

### US16 — Passer commande en ligne (portail client) (Won't)

**Épic :** Gestion des commandes · **Besoin :** Hors BF · **Points :** 8 · **Label :** Wont

> En tant que **client**, je veux **commander moi-même depuis un portail web** afin de **commander à toute heure sans appeler**.

- **Critère 1** : Exclu de la première version : à réévaluer après la phase 2, selon l'adoption de l'ERP par les commerciaux.

## Épic E2 — Livraison et stock

_Stock en temps réel, alertes, bon de livraison et validation de livraison._

### US05 — Consulter le stock disponible (Must)

**Épic :** Livraison et stock · **Besoin :** BF02 · **Points :** 3 · **Label :** Must

> En tant que **commercial**, je veux **consulter le stock disponible par article en temps réel** afin de **promettre au client des quantités réellement livrables**.

- **Critère 1** : Étant donné un article, quand je le recherche par nom ou référence, alors la quantité disponible (stock moins réservations) s'affiche.
- **Critère 2** : Étant donné une livraison validée, quand j'actualise l'écran, alors le stock reflète la sortie en moins de 1 minute.

### US06 — Alerter en cas de stock insuffisant (Must)

**Épic :** Livraison et stock · **Besoin :** BF03 · **Points :** 3 · **Label :** Must

> En tant que **commercial**, je veux **être alerté dès qu'un article demandé dépasse le stock disponible** afin de **prévenir le client avant la livraison**.

- **Critère 1** : Étant donné une quantité supérieure au stock, quand je valide la ligne, alors une alerte indique la quantité disponible.
- **Critère 2** : Étant donné une alerte affichée, quand je choisis de réduire la quantité ou d'accepter un reliquat, alors la commande est enregistrée avec ce choix.
- **Critère 3** : Étant donné un client qui refuse l'ajustement, quand j'abandonne la commande, alors elle passe à « Annulée ».

### US07 — Proposer une alternative en cas de rupture (Should)

**Épic :** Livraison et stock · **Besoin :** BF03 · **Points :** 5 · **Label :** Should

> En tant que **commercial**, je veux **voir des articles de substitution quand un produit est en rupture** afin de **sauver la vente**.

- **Critère 1** : Étant donné un article en rupture, quand l'alerte s'affiche, alors le système propose les articles de même catégorie en stock.
- **Critère 2** : Étant donné une alternative choisie, quand je la valide, alors la ligne est remplacée et le prix est recalculé.

### US08 — Générer le bon de livraison (Must)

**Épic :** Livraison et stock · **Besoin :** BF04 · **Points :** 5 · **Label :** Must

> En tant que **magasinier**, je veux **recevoir automatiquement un bon de livraison pour chaque commande confirmée** afin de **préparer la commande sans fichier Excel**.

- **Critère 1** : Étant donné une commande avec stock suffisant, quand elle passe à « Confirmée », alors un bon de livraison numéroté est créé.
- **Critère 2** : Étant donné un bon de livraison, quand je l'imprime ou l'affiche sur tablette, alors il liste articles, quantités, client et adresse.
- **Critère 3** : Étant donné un bon de livraison, quand je démarre la préparation, alors la commande passe à « En préparation » et n'est plus modifiable (RG6).

### US09 — Valider la livraison (Must)

**Épic :** Livraison et stock · **Besoin :** BF05 · **Points :** 5 · **Label :** Must

> En tant que **magasinier**, je veux **valider la livraison dans l'ERP après préparation** afin de **mettre à jour le stock et déclencher la facturation**.

- **Critère 1** : Étant donné un bon de livraison préparé, quand je valide la livraison, alors le statut passe à « Livrée » et le stock est décrémenté.
- **Critère 2** : Étant donné une livraison validée, quand le système la traite, alors la facture est générée sans nouvelle saisie.

### US10 — Enregistrer un écart de livraison (Must)

**Épic :** Livraison et stock · **Besoin :** BF05 · **Points :** 3 · **Label :** Must

> En tant que **magasinier**, je veux **saisir les quantités réellement livrées en cas d'écart** afin de **facturer ce qui a vraiment été livré**.

- **Critère 1** : Étant donné une livraison partielle, quand je saisis la quantité réelle, alors le reliquat reste ouvert et le stock est ajusté.
- **Critère 2** : Étant donné un écart saisi, quand la facture est générée, alors elle porte uniquement les quantités livrées.

## Épic E3 — Facturation et suivi

_Facture automatique, contrôle comptable, notifications et tableau de bord._

### US11 — Générer la facture automatiquement (Must)

**Épic :** Facturation et suivi · **Besoin :** BF06 · **Points :** 5 · **Label :** Must

> En tant que **comptable**, je veux **obtenir une facture générée automatiquement après la livraison** afin de **supprimer la ressaisie et accélérer la facturation**.

- **Critère 1** : Étant donné une livraison validée, quand la facture est créée, alors elle reprend client, articles, quantités livrées, prix et TVA de la commande.
- **Critère 2** : Étant donné une commande non livrée, quand je tente de la facturer, alors le système refuse (règle RG2).

### US12 — Contrôler et envoyer la facture (Must)

**Épic :** Facturation et suivi · **Besoin :** BF06 · **Points :** 3 · **Label :** Must

> En tant que **comptable**, je veux **contrôler la facture générée puis l'envoyer au client depuis l'ERP** afin de **garantir l'exactitude avant envoi**.

- **Critère 1** : Étant donné une facture générée, quand je l'ouvre, alors je peux la corriger ou la valider avant envoi.
- **Critère 2** : Étant donné une facture validée, quand je l'envoie, alors le client la reçoit par e-mail en PDF, la facture est marquée « Envoyée » et la commande passe à « Facturée ».

### US13 — Suivre l'état d'une commande (Must)

**Épic :** Facturation et suivi · **Besoin :** BF07 · **Points :** 3 · **Label :** Must

> En tant que **commercial**, je veux **voir à tout moment l'état d'une commande (enregistrée, à valider, confirmée, en préparation, livrée, facturée ou annulée)** afin de **renseigner le client sans appeler le magasin**.

- **Critère 1** : Étant donné une commande, quand j'ouvre son détail, alors son statut et l'historique daté des changements s'affichent.
- **Critère 2** : Étant donné une liste de commandes, quand je filtre par statut ou par client, alors seules les commandes correspondantes apparaissent.

### US14 — Notifier le client de l'avancement (Could)

**Épic :** Facturation et suivi · **Besoin :** BF07 · **Points :** 5 · **Label :** Could

> En tant que **client**, je veux **être prévenu quand ma commande est confirmée, livrée et facturée** afin de **ne plus avoir à relancer le commercial**.

- **Critère 1** : Étant donné une commande qui change de statut, quand le statut est « Confirmée », « Livrée » ou « Facturée », alors le client reçoit un message WhatsApp ou e-mail.
- **Critère 2** : Étant donné un client sans contact renseigné, quand le statut change, alors aucune erreur n'est levée et l'événement est tracé.

### US15 — Consulter le tableau de bord des ventes (Should)

**Épic :** Facturation et suivi · **Besoin :** BF08 · **Points :** 5 · **Label :** Should

> En tant que **responsable**, je veux **consulter un tableau de bord des ventes, des erreurs et des ruptures** afin de **piloter l'activité et mesurer les gains du projet**.

- **Critère 1** : Étant donné une période choisie, quand j'ouvre le tableau de bord, alors je vois chiffre d'affaires, nombre de commandes et top clients.
- **Critère 2** : Étant donné le même écran, quand je le consulte, alors j'y trouve le délai commande → livraison, le délai livraison → facture et le nombre de ruptures.
