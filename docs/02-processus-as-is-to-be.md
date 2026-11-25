# Modélisation des processus AS-IS / TO-BE (BPMN 2.0)

Modèles ouvrables dans **Camunda Modeler** ou Bizagi : [as-is.bpmn](../bpmn/as-is.bpmn) · [to-be.bpmn](../bpmn/to-be.bpmn).
Exports images : [as-is.png](../bpmn/img/as-is.png) · [to-be.png](../bpmn/img/to-be.png) (versions SVG dans le même dossier).

## 1. Processus AS-IS (situation actuelle)

Deux pools : le **Client**, externe à l'entreprise (boîte noire), et **AtlasBoissons** avec 3 couloirs (Commercial, Magasinier, Comptable). Les échanges avec le client sont des flux de messages (pointillés). Les annotations rouges signalent les tâches problématiques.

![AS-IS](../bpmn/img/as-is.png)

### Irritants

| # | Tâche | Irritant | Conséquence |
|---|---|---|---|
| I1 | Passer la commande (téléphone / WhatsApp) | Canaux non structurés, aucune trace fiable | Commandes oubliées ou mal comprises |
| I2 | Noter la commande dans Excel | **Saisie manuelle** | Erreurs de quantité, pas de visibilité pour les autres |
| I3 | Vérifier le stock à la main | **Vérification manuelle**, lente | Ruptures découvertes trop tard |
| I4 | Prévenir le commercial, rappeler le client | **Rappel du client** | Temps perdu, livraison retardée |
| I5 | Ressaisir la commande (comptabilité) | **Ressaisie** | Nouvelles erreurs, double travail |
| I6 | Établir la facture dans Word ou Excel | Facture manuelle | **Facture tardive**, trésorerie retardée |
| I7 | Ensemble du processus | Aucun suivi d'état | Les clients appellent pour savoir où en est leur commande |

## 2. Processus TO-BE (cible)

Mêmes pools, avec deux couloirs supplémentaires : **ERP**, qui exécute les tâches répétitives, et **Responsable**, qui approuve les commandes dont le montant dépasse le seuil (RG3).

**Décisions du processus :** stock suffisant ? (sinon le client accepte un ajustement ou la commande est annulée), puis montant supérieur au seuil ? (approbation ou refus). Le bon de livraison n'est créé qu'après confirmation de la commande.

![TO-BE](../bpmn/img/to-be.png)

**Ce qui disparaît :** les ressaisies (Excel puis comptabilité), la vérification manuelle du stock, les échanges de fichiers et la facture faite à la main.

**Ce qui est gagné :** rapidité (stock vérifié et bon de livraison créés en quelques secondes, facture générée dès la livraison validée), fiabilité (une seule saisie, donc moins d'erreurs) et suivi (statut de chaque commande visible en temps réel).

## 3. Correspondance irritants → solution → besoins

| Irritant | Solution TO-BE | Besoin (cahier des charges) | Stories |
|---|---|---|---|
| I1 | Chaque commande est saisie dans l'ERP, avec un numéro unique et l'historique du client | BF01 | US01, US03 |
| I2, I5 | Saisie unique et bon de livraison généré : plus de fichier à envoyer ni de ressaisie | BF01, BF04 | US01, US02, US08 |
| I3 | Stock en temps réel | BF02 | US05 |
| I4 | Alerte immédiate en cas de rupture, avec ajustement ou annulation | BF03 | US06, US07 |
| I6 | Validation de la livraison qui met le stock à jour et génère la facture | BF05, BF06 | US09, US10, US11, US12 |
| I7 | Suivi de l'état d'une commande (notification du client en option) | BF07 | US13, US14 |
| Pilotage | Tableau de bord | BF08 | US15 |
| Maîtrise du risque | Approbation des commandes au-dessus du seuil | BF09 | US04 |
