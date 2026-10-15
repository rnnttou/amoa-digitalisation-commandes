# Modélisation UML

Diagrammes en Mermaid (rendus nativement par GitHub).

## 1. Cas d'utilisation

```mermaid
flowchart LR
  D((Distributeur))
  C((Commercial))
  A((ADV))
  P((Préparateur))
  L((Livreur))
  F((Facturation))
  SI((ERP))

  subgraph Plateforme de commande
    U1[Consulter catalogue et prix]
    U2[Créer / recommander une commande]
    U3[Suivre le statut]
    U4[Déclarer un litige]
    U5[Saisir une commande terrain]
    U6[Traiter les exceptions]
    U7[Gérer comptes et droits]
    U8[Préparer la commande]
    U9[Livrer et collecter l'e-POD]
    U10[Facturer et émettre un avoir]
    U11[Synchroniser les référentiels]
  end

  D --- U1 & U2 & U3 & U4
  C --- U5
  A --- U6 & U7
  P --- U8
  L --- U9
  F --- U10
  SI --- U11
```

## 2. Séquence — commande avec contrôle automatique

```mermaid
sequenceDiagram
  actor D as Distributeur
  participant P as Portail
  participant R as Moteur de règles
  participant E as ERP
  participant N as Notifications
  actor A as ADV

  D->>P: Valide le panier
  P->>R: Contrôler(commande)
  R->>E: Stock disponible ? Encours ?
  E-->>R: Stock, plafond, impayés
  alt Contrôles OK
    R-->>P: Validée
    P->>E: Transmettre la commande
    P->>N: Confirmation client
    N-->>D: E-mail / SMS
  else Exception
    R-->>P: En exception (motif)
    P->>A: Alerte file d'exceptions
    A->>P: Décision (valider / modifier / refuser)
    P->>N: Notification client
    N-->>D: Proposition ou confirmation
  end
```

## 3. Modèle de données conceptuel

```mermaid
classDiagram
  class Client {
    +id
    +raisonSociale
    +plafondCredit
    +zone
  }
  class Utilisateur {
    +id
    +email
    +role
  }
  class Produit {
    +reference
    +libelle
    +famille
    +marque
  }
  class Conditionnement {
    +type
    +quantite
    +consigne
  }
  class Tarif {
    +prixNet
    +debut
    +fin
  }
  class Commande {
    +numero
    +statut
    +dateLivraisonSouhaitee
    +montantTotal
    +canal
  }
  class LigneCommande {
    +quantite
    +prixUnitaire
  }
  class Livraison {
    +creneau
    +statut
  }
  class PreuveLivraison {
    +signature
    +horodatage
    +photo
  }
  class Facture {
    +numero
    +montant
    +dateEmission
  }
  class Litige {
    +motif
    +statut
    +decision
  }
  Client "1" --> "*" Utilisateur
  Client "1" --> "*" Commande
  Client "1" --> "*" Tarif
  Produit "1" --> "*" Conditionnement
  Produit "1" --> "*" Tarif
  Commande "1" *-- "*" LigneCommande
  LigneCommande "*" --> "1" Conditionnement
  Commande "1" --> "0..1" Livraison
  Livraison "1" --> "0..1" PreuveLivraison
  Commande "1" --> "0..1" Facture
  Commande "1" --> "*" Litige
```

## 4. Cycle de vie d'une commande

```mermaid
stateDiagram-v2
  [*] --> Brouillon
  Brouillon --> EnControle: Validation client
  EnControle --> Confirmee: Contrôles OK
  EnControle --> EnException: Rupture / crédit / prix
  EnException --> Confirmee: Accord ADV ou client
  EnException --> Annulee: Refus
  Confirmee --> EnPreparation: Picking démarré
  Confirmee --> Annulee: Annulation client
  EnPreparation --> PreteExpedier: Picking clôturé
  PreteExpedier --> EnLivraison: Départ tournée
  EnLivraison --> Livree: e-POD sans écart
  EnLivraison --> LivreeAvecEcart: e-POD avec écart
  LivreeAvecEcart --> Livree: Écart traité
  Livree --> Facturee: Facture émise
  Facturee --> [*]
  Annulee --> [*]
```

## 5. Architecture applicative cible (vue de contexte)

```mermaid
flowchart TB
  subgraph Utilisateurs
    D[Distributeur : portail]
    C[Commercial : appli mobile]
    O[Entrepôt : tablette]
    L[Livreur : terminal]
    A[ADV : back-office]
  end
  API[API de commande et moteur de règles]
  DB[(Base de données)]
  NOTIF[Service de notifications]
  INT[Connecteur ERP]
  ERP[(ERP existant)]
  BI[Tableau de bord KPI]

  D & C & O & L & A --> API
  API --> DB
  API --> NOTIF
  API --> INT --> ERP
  DB --> BI
```
