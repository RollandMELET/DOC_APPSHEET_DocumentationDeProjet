# Tables Principales - Application URRATS

## Tables de Base de Données Métier

### 🏗️ **BPU** (14 colonnes)
**Bordereau de Prix Unitaires**
- Colonnes clés: Ref Interne - Prestation, Description/Catégorie, SousCategorie, Codet, Libellé
- Usage: Définition des prestations et tarification

### 📦 **CatalogueGeneralObjetGenerique** (20 colonnes) 
**Catalogue Produits**
- Colonnes clés: ID_Produit, RefInterne, TypeDeComposant, TypeTraca, CODET, METIER
- Usage: Gestion du catalogue produits avec traçabilité

### 🔧 **DATATEC** (40 colonnes)
**Données Techniques**
- Colonnes clés: ID, DescriptionCategorie, SousCategorie, TypeDeComposant
- Usage: Spécifications techniques des composants

### 📋 **CommandeENEDISGeneral** (68 colonnes)
**Commandes ENEDIS**
- Colonnes clés: CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
- Usage: Gestion des commandes pour ENEDIS (gestionnaire réseau électricité)

## Tables de Stock et Inventory

### 📊 **StockTransformateurHTBT** (31 colonnes)
**Stock Transformateurs Haute/Basse Tension**
- Colonnes clés: ID_TRANSFO, GIAI, CODET, Ref_Interne
- Usage: Gestion stock transformateurs électriques

### 🔌 **StockTableauxHTAUnitéFonctionnellesHTA** (22 colonnes)
**Stock Tableaux HTA**
- Usage: Gestion tableaux électriques haute tension

### ⚡ **StockTableauBTTIPI** (19 colonnes)
**Stock Tableaux Basse Tension TIPI**
- Usage: Gestion tableaux basse tension avec système TIPI

### 📦 **MouvementStockQT** (11 colonnes)
**Mouvements de Stock**
- Colonnes clés: ID_Mouvement, ID_Produit, Quantité, GIAI
- Usage: Traçabilité des mouvements de stock

## Tables Opérationnelles

### 🏭 **PAC** (108 colonnes)
**Postes d'Assemblage de Composants**
- Colonnes clés: PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
- Usage: Gestion des postes d'assemblage avec traçabilité GS1

### 📄 **BL** (45 colonnes)
**Bons de Livraison**
- Colonnes clés: ID_BL, BL_Numero, BL_360sc, Statut_BL
- Usage: Gestion des bons de livraison

### 🧾 **OF COULEUR** (28 colonnes)
**Ordres de Fabrication Couleur**
- Colonnes clés: OFC_ID, PB_Type_REF, PB_sGTIN, OFC-STATUT
- Usage: Gestion des ordres de fabrication par couleur

### 🔨 **PiecesBeton** (30 colonnes)
**Pièces Béton**
- Colonnes clés: PB_ID, PB_GTIN, PB_sGTIN, PB-Statut
- Usage: Gestion des pièces en béton avec traçabilité

## Tables de Gestion

### 👥 **Users** (25 colonnes)
**Utilisateurs**
- Colonnes clés: User_Email, User_Role, User_Nom, User_Prénom
- Usage: Gestion des utilisateurs et droits d'accès

### 🏢 **Fournisseur** (12 colonnes)
**Fournisseurs**
- Colonnes clés: FournisseurID, NomFournisseur, ContactPrincipal, EmailContact
- Usage: Gestion des fournisseurs

### 🔧 **Ressources** (22 colonnes)
**Ressources**
- Colonnes clés: Ressource-ID, Ressource_Type, Resource_Nom
- Usage: Gestion des ressources de production

### 📈 **Amélioration Continue** (15 colonnes)
**Amélioration Continue**
- Colonnes clés: AmeliorationID, DateConstat, AuteurConstat, TypeDemande
- Usage: Suivi des améliorations et non-conformités

## Analyse
- **Secteur**: Industrie électrique/énergie (ENEDIS, transformateurs, tableaux électriques)
- **Process**: Fabrication sur commande avec traçabilité complète (GS1, GIAI)
- **Integration**: Système 360SmartConnect pour liens avec ERP externe
- **Automatisation**: Nombreux workflows automatisés (91 tables dont ~70 de process)