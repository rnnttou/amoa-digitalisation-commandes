# Modélisation des processus AS-IS / TO-BE (BPMN 2.0)

Modèles ouvrables dans **Camunda Modeler** ou Bizagi : [as-is.bpmn](../bpmn/as-is.bpmn) · [to-be.bpmn](../bpmn/to-be.bpmn).
Exports images : [as-is.png](../bpmn/img/as-is.png) · [to-be.png](../bpmn/img/to-be.png) (versions SVG dans le même dossier).

## 1. Processus AS-IS (situation actuelle)

Pool « AtlasBoissons » avec 4 couloirs : Client, Commercial, Magasinier, Comptable. Les annotations rouges signalent les tâches problématiques.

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

Même pool, avec un couloir supplémentaire **ERP** qui exécute les tâches répétitives.

![TO-BE](../bpmn/img/to-be.png)

**Ce qui disparaît :** les ressaisies (Excel puis comptabilité), la vérification manuelle du stock, les échanges de fichiers et la facture faite à la main.

**Ce qui est gagné :** rapidité (stock vérifié et bon de livraison créés en quelques secondes, facture générée dès la livraison validée), fiabilité (une seule saisie, donc moins d'erreurs) et suivi (statut de chaque commande visible en temps réel).

## 3. Correspondance irritants → solution → besoins

| Irritant | Solution TO-BE | Besoin (cahier des charges) | Stories |
|---|---|---|---|
| I2, I5 | Saisie unique dans l'ERP | BF01 | US01, US02, US03 |
| I3 | Stock en temps réel | BF02 | US05 |
| I4 | Alerte automatique en cas de rupture | BF03 | US06, US07 |
| I1 | Bon de livraison généré par l'ERP | BF04 | US08 |
| I3, I5 | Validation de livraison qui met le stock à jour | BF05 | US09, US10 |
| I6 | Facture générée automatiquement | BF06 | US11, US12 |
| I7 | Suivi de l'état d'une commande | BF07 | US13, US14 |
| Pilotage | Tableau de bord | BF08 | US15 |
