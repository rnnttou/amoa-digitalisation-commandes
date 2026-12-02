# Cahier de recette — ERP de gestion des commandes AtlasBoissons

Références : [Cahier des charges](03-cahier-des-charges.md) · [Backlog](../backlog/user-stories.md) · [Suivi Excel](../recette/suivi-recette.xlsx)

> Fichier généré par `tools/generate_recette.py`. Le cas est fictif : les tests sont **préparés, pas exécutés**. Les données de test sont des hypothèses.

## 1. Objectif et périmètre

Vérifier que l'ERP répond aux besoins des utilisateurs avant le pilote. Le périmètre est celui du MVP : les **10 stories *Must***, couvertes par **25 cas de test**. Les stories *Should* et *Could* seront recettées avec leur version.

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

### Gestion des commandes

| ID | Story | Cas de test | Prérequis | Étapes | Résultat attendu | Criticité |
|---|---|---|---|---|---|---|
| CT01 | US01-C1 | Enregistrer une commande | Client CLI-001 existant | Choisir CLI-001 ; ajouter 10 EAU-150 ; enregistrer | Commande « Enregistrée » avec un numéro unique ; montant de 400 MAD | Bloquant |
| CT02 | US01-C2 | Confirmer une commande sous le seuil | Commande « Enregistrée » de 400 MAD, stock suffisant | Confirmer la commande | Statut « Confirmée », sans demande d'approbation | Bloquant |
| CT03 | US01-C2 | Cas limite : montant égal au seuil | Commande « Enregistrée » de 500 EAU-150 (20 000 MAD) | Confirmer la commande | Statut « Confirmée » : le seuil n'est pas dépassé (RG3) | Majeur |
| CT04 | US04-C1 | Confirmer une commande au-dessus du seuil | Commande « Enregistrée » de 600 EAU-150 (24 000 MAD) | Confirmer la commande | Statut « À valider » ; le responsable est notifié | Bloquant |
| CT05 | US04-C2 | Approuver une commande importante | Commande « À valider » | Ouvrir la commande ; approuver | Statut « Confirmée » ; le commercial est informé | Bloquant |
| CT06 | US04-C2 | Refuser une commande importante | Commande « À valider » | Ouvrir la commande ; refuser avec un motif | Statut « Annulée » ; le commercial est informé du motif | Majeur |

### Livraison et stock

| ID | Story | Cas de test | Prérequis | Étapes | Résultat attendu | Criticité |
|---|---|---|---|---|---|---|
| CT07 | US05-C1 | Consulter le stock disponible | EAU-150 : 1 000 en stock, 100 réservés | Rechercher EAU-150 par référence, puis par nom | 900 unités disponibles dans les deux cas (RG5) | Bloquant |
| CT08 | US05-C2 | Stock à jour après une livraison | Livraison de 10 EAU-150 validée | Actualiser l'écran de stock | La sortie de 10 unités est visible en moins de 1 minute | Majeur |
| CT09 | US06-C1 | Alerter en cas de rupture | SOD-033 : 50 disponibles | Saisir 60 SOD-033 ; valider la ligne | Alerte affichée avec la quantité disponible (50) | Bloquant |
| CT10 | US06-C2 | Réduire la quantité après une alerte | Alerte affichée sur SOD-033 | Réduire la quantité à 50 ; enregistrer | Commande enregistrée pour 50 unités | Majeur |
| CT11 | US06-C2 | Accepter un reliquat | Alerte affichée sur SOD-033 | Accepter le reliquat ; enregistrer | Commande enregistrée : 50 à livrer et 10 en reliquat | Majeur |
| CT12 | US06-C3 | Abandonner la commande | Alerte affichée, le client refuse l'ajustement | Abandonner la commande | Statut « Annulée » | Majeur |
| CT13 | US08-C1 | Créer le bon de livraison | Commande « Enregistrée », stock suffisant | Confirmer la commande (commercial) ; ouvrir la liste des bons | Un bon de livraison numéroté est créé | Bloquant |
| CT14 | US08-C2 | Lire le bon de livraison | Bon de livraison créé | Afficher le bon sur tablette ; l'imprimer | Articles, quantités, client et adresse sont présents et justes | Majeur |
| CT15 | US08-C3 | Démarrer la préparation | Bon de livraison créé | Démarrer la préparation ; tenter de modifier la commande | Statut « En préparation » ; la modification est refusée (RG6) | Majeur |
| CT16 | US09-C1 | Valider la livraison | Commande de 10 EAU-150 « En préparation » ; stock physique de 1 000 | Valider la livraison | Statut « Livrée » ; stock physique de 990 (RG4) | Bloquant |
| CT17 | US09-C2 | Déclencher la facture | Livraison validée | Ouvrir la commande livrée | Facture générée sans nouvelle saisie | Bloquant |
| CT18 | US10-C1 | Enregistrer une livraison partielle | Commande de 20 EAU-150 « En préparation » | Saisir 15 unités livrées ; valider | Reliquat de 5 ouvert ; stock physique diminué de 15 | Bloquant |
| CT19 | US10-C2 | Facturer les quantités livrées | Livraison partielle : 15 sur 20 | Ouvrir la facture générée | Facture de 15 unités, et non de 20 (RG7) | Bloquant |

### Facturation et suivi

| ID | Story | Cas de test | Prérequis | Étapes | Résultat attendu | Criticité |
|---|---|---|---|---|---|---|
| CT20 | US11-C1 | Contrôler le contenu de la facture | Livraison validée | Comparer la facture à la commande et à la livraison | Client, articles, quantités livrées, prix et TVA sont justes | Bloquant |
| CT21 | US11-C2 | Refuser une facture avant livraison | Commande « Confirmée », non livrée | Tenter de facturer la commande | Action refusée (RG2) | Bloquant |
| CT22 | US12-C1 | Corriger puis valider une facture | Facture « Brouillon » | Ouvrir ; corriger ; valider | La correction est enregistrée et la facture est prête à l'envoi | Majeur |
| CT23 | US12-C2 | Envoyer la facture | Facture validée ; e-mail du client renseigné | Envoyer la facture | PDF reçu ; facture « Envoyée » ; commande « Facturée » | Bloquant |
| CT24 | US13-C1 | Suivre l'état d'une commande | Commande passée par plusieurs statuts | Ouvrir le détail de la commande | Statut actuel et historique daté affichés | Majeur |
| CT25 | US13-C2 | Filtrer les commandes | Commandes de plusieurs clients et statuts | Filtrer par statut, puis par client | Seules les commandes correspondantes apparaissent | Mineur |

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
