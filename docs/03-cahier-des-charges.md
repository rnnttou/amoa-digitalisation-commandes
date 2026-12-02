# Cahier des charges fonctionnel — ERP de gestion des commandes AtlasBoissons

Références : [Note de cadrage](01-note-de-cadrage.md) · [Processus](02-processus-as-is-to-be.md) · [Backlog](../backlog/user-stories.md) · [UML](04-uml.md)

## 1. Contexte et objectifs

AtlasBoissons (Casablanca, 3 commerciaux, 1 entrepôt, environ 150 clients) gère ses commandes par téléphone, WhatsApp et Excel, avec plusieurs ressaisies, des erreurs de quantités, des ruptures découvertes tard, des factures en retard et aucun suivi des commandes.

**Objectifs :** réduire les erreurs de commande, supprimer les ressaisies, livrer plus vite, facturer automatiquement et suivre chaque commande. Le périmètre va de la réception de la commande jusqu'à la facture (achats fournisseurs, paie et production exclus).

## 2. Acteurs et rôles

| Acteur | Rôle dans le système |
|---|---|
| Commercial | Saisit et suit les commandes, gère les ruptures avec le client |
| Magasinier | Consulte le bon de livraison, prépare et valide la livraison |
| Comptable | Contrôle et envoie les factures |
| Responsable (direction) | Approuve les commandes importantes, consulte le tableau de bord |
| Client | Reçoit les notifications, la livraison et la facture (pas d'accès direct en v1) |

## 3. Besoins fonctionnels

| Réf. | Besoin | Acteur | Priorité | Stories |
|---|---|---|---|---|
| BF01 | Saisir une commande client (une seule fois) | Commercial | Must | US01, US02, US03 |
| BF02 | Consulter le stock disponible | Commercial, magasinier | Must | US05 |
| BF03 | Alerter en cas de stock insuffisant | Commercial | Must | US06, US07 |
| BF04 | Générer le bon de livraison | Magasinier | Must | US08 |
| BF05 | Valider la livraison (mise à jour du stock) | Magasinier | Must | US09, US10 |
| BF06 | Générer la facture automatiquement | Comptable | Must | US11, US12 |
| BF07 | Suivre l'état d'une commande (notification du client en option, US14 Could) | Commercial | Must | US13, US14 |
| BF08 | Tableau de bord des ventes | Responsable | Should | US15 |
| BF09 | Approuver les commandes au-dessus du seuil | Responsable | Must | US04 |

Détail et critères d'acceptation : voir le [backlog](../backlog/user-stories.md).

## 4. Besoins non fonctionnels

| Catégorie | Exigence |
|---|---|
| Accès par profil | Quatre profils (commercial, magasinier, comptable, responsable) avec droits distincts ; le magasinier ne voit pas les prix d'achat, le commercial ne modifie pas une facture |
| Disponibilité | Accessible pendant les heures d'ouverture (7 h à 20 h), 99 % du temps |
| Mobilité | Utilisation sur tablette par les commerciaux chez le client (interface adaptée, en ligne ; mode hors ligne à étudier) |
| Sauvegarde | Sauvegarde automatique quotidienne, conservation 30 jours, test de restauration trimestriel |
| Performance | Affichage d'un écran en moins de 3 secondes, vérification de stock en moins de 2 secondes |
| Sécurité | Authentification individuelle, mots de passe robustes, traçabilité des modifications |
| Ergonomie | Prise en main en moins de 2 heures de formation par profil |
| Données | Conformité à la loi 09-08 (protection des données personnelles, Maroc) |

## 5. Règles de gestion

| Réf. | Règle |
|---|---|
| RG1 | Chaque commande reçoit un numéro unique à l'enregistrement. |
| RG2 | Une commande ne peut être **facturée qu'après livraison validée**. |
| RG3 | Une commande dont le montant dépasse un **seuil** (hypothèse : 20 000 MAD) doit être validée par le responsable. |
| RG4 | Le stock est décrémenté à la **validation de la livraison**, pas à la saisie. |
| RG5 | Le stock disponible = stock physique − quantités réservées par des commandes enregistrées. |
| RG6 | Une commande n'est modifiable ou annulable que tant qu'elle n'est pas « En préparation ». Une commande confirmée puis modifiée repasse à « Enregistrée » et son bon de livraison est annulé. |
| RG7 | La facture reprend les **quantités réellement livrées** et les prix de la commande. |
| RG8 | Les prix, remises et taux de TVA sont paramétrés par article et par client (pas de saisie libre en v1). |

### Statuts d'une commande

| Statut | Signification | Statut suivant |
|---|---|---|
| Enregistrée | Saisie dans l'ERP, pas encore confirmée | Confirmée, À valider, Annulée |
| À valider | Montant au-dessus du seuil, attente du responsable | Confirmée, Annulée |
| Confirmée | Commande ferme, bon de livraison créé | En préparation, Enregistrée (modification), Annulée |
| En préparation | Préparation commencée, commande non modifiable | Livrée |
| Livrée | Livraison validée avec les quantités réelles | Facturée |
| Facturée | Facture envoyée au client | (fin) |
| Annulée | Abandon du client ou refus du responsable | (fin) |

La facture a son propre statut : « Brouillon » à sa génération, puis « Envoyée ».

## 6. Contraintes et planning indicatif

**Contraintes :** budget limité (PME, solution standard paramétrée de préférence au développement spécifique), reprise des données depuis Excel, bascule sans interrompre les livraisons, équipe sans compétences informatiques internes.

| Phase | Contenu | Durée |
|---|---|---|
| 1 | Cadrage et diagnostic | 3 semaines |
| 2 | Choix de la solution et paramétrage (Must) | 6 semaines |
| 3 | Migration des données, recette | 4 semaines |
| 4 | Formation et pilote avec 1 commercial | 3 semaines |
| 5 | Déploiement, puis Should/Could | 4 semaines + |

## 7. Recette

Les critères d'acceptation de chaque story servent de scénarios de test, détaillés dans le [cahier de recette](05-cahier-de-recette.md). Le MVP est accepté lorsque toutes les stories *Must* sont recettées et qu'une semaine de pilote s'est déroulée sans anomalie bloquante.
