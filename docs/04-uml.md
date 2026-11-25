# Modélisation UML (Mermaid)

## 1. Cas d'utilisation

```mermaid
flowchart LR
  C((Commercial))
  M((Magasinier))
  K((Comptable))
  R((Responsable))
  subgraph ERP AtlasBoissons
    U1[Saisir une commande]
    U2[Consulter le stock]
    U3[Traiter une alerte de rupture]
    U4[Suivre l'état d'une commande]
    U5[Générer le bon de livraison]
    U6[Valider la livraison]
    U7[Contrôler et envoyer la facture]
    U8[Valider une commande importante]
    U9[Consulter le tableau de bord]
  end
  C --- U1 & U2 & U3 & U4
  M --- U2 & U5 & U6
  K --- U7
  R --- U8 & U9
```

## 2. Séquence : saisie d'une commande jusqu'à la facture

```mermaid
sequenceDiagram
  actor C as Commercial
  participant E as ERP
  actor R as Responsable
  actor M as Magasinier
  actor K as Comptable
  C->>E: Saisir la commande
  E->>E: Vérifier le stock
  alt Stock insuffisant
    E-->>C: Alerte rupture
    C->>E: Ajuster ou annuler la commande
  end
  C->>E: Confirmer la commande
  opt Montant au-dessus du seuil
    E-->>R: Demande d'approbation
    R->>E: Approuver (un refus annule la commande)
  end
  E-->>M: Bon de livraison
  M->>E: Démarrer la préparation
  M->>E: Valider la livraison (quantités réelles)
  E->>E: Mettre à jour le stock
  E-->>K: Facture générée
  K->>E: Contrôler et envoyer
```

## 3. Modèle de données

```mermaid
classDiagram
  class Client { +id +nom +adresse +contact }
  class Article { +reference +libelle +prixVente +tva +stock }
  class Commande { +numero +date +statut +montant }
  class LigneCommande { +quantite +prixUnitaire }
  class BonLivraison { +numero +date +statut }
  class Facture { +numero +date +montant +statut }
  Client "1" --> "*" Commande
  Commande "1" *-- "*" LigneCommande
  LigneCommande "*" --> "1" Article
  Commande "1" --> "0..1" BonLivraison
  BonLivraison "1" --> "0..1" Facture
```

## 4. Cycle de vie d'une commande

```mermaid
stateDiagram-v2
  state "Enregistrée" as Enregistree
  state "À valider" as AValider
  state "Confirmée" as Confirmee
  state "En préparation" as EnPreparation
  state "Livrée" as Livree
  state "Facturée" as Facturee
  state "Annulée" as Annulee
  [*] --> Enregistree
  Enregistree --> AValider: Confirmation, montant au-dessus du seuil
  Enregistree --> Confirmee: Confirmation
  AValider --> Confirmee: Approuvée
  AValider --> Annulee: Refusée
  Confirmee --> Enregistree: Modification
  Confirmee --> EnPreparation: Préparation démarrée
  Enregistree --> Annulee: Annulation
  Confirmee --> Annulee: Annulation
  EnPreparation --> Livree: Livraison validée
  Livree --> Facturee: Facture envoyée
  Facturee --> [*]
  Annulee --> [*]
```
