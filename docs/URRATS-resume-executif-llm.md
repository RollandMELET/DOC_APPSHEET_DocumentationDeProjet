# Résumé Exécutif URRATS - Pour Contexte LLM

## 🎯 **Application**: URRATS (Gestion Industrielle Électrique)

### **Architecture Globale**
- **91 tables** identifiées (22 métier + 69 automation/process)
- **Secteur**: Industrie électrique (transformateurs, tableaux, ENEDIS)
- **Type**: MES (Manufacturing Execution System) avec traçabilité complète
- **Integration**: 360SmartConnect (ERP principal)

---

## 📊 **Données Métier Principales**

### **Produits & Catalogue**
```
BPU (14 col): Bordereau prix unitaires
CatalogueGeneralObjetGenerique (20 col): Catalogue produits
DATATEC (40 col): Spécifications techniques
```

### **Commandes & Production**
```
CommandeENEDISGeneral (68 col): Commandes ENEDIS
PAC (108 col): Postes Assemblage Composants [GS1/GIAI]
OF COULEUR (28 col): Ordres fabrication couleur
PiecesBeton (30 col): Pièces béton [GS1 tracées]
```

### **Stock & Logistique**
```
StockTransformateurHTBT (31 col): Stock transformateurs HT/BT
StockTableauxHTAUnitéFonctionnellesHTA (22 col): Tableaux HTA
StockTableauBTTIPI (19 col): Tableaux BT TIPI
MouvementStockQT (11 col): Mouvements stock
BL (45 col): Bons livraison
```

### **Gestion**
```
Users (25 col): Utilisateurs/droits
Fournisseur (12 col): Fournisseurs
Ressources (22 col): Ressources production
Amélioration Continue (15 col): Non-conformités/améliorations
```

---

## ⚙️ **Automatisation (69 Process Tables)**

### **Workflows Critiques**
1. **GenerationOFPAC**: Auto-création ordres fabrication → 360SC
2. **GenerationBL**: Auto-génération bons livraison + PDF
3. **ProcessEnvoiARDetail**: Accusés réception automatiques
4. **FichePostePhotoDatamatrixEnveloppe**: Traçabilité GS1
5. **User Activation/Desactivation**: Gestion utilisateurs 360SC

### **Intégrations API**
- `creerOFPrincipalEtElec360sc`
- `creerOFPrincipalEtTIPI360sc` 
- `CallDecodeGS1`
- `ExécuterScriptGénérationPDFBL`

---

## 🔧 **Technologies & Standards**

### **Traçabilité**
- **GS1**: Codes-barres standardisés (PAC_GTIN, PB_GTIN)
- **GIAI**: Global Individual Asset Identifier
- **DataMatrix**: Codes 2D pour traçabilité fine

### **Systèmes**
- **AppSheet**: Interface/workflows
- **360SmartConnect**: ERP backend
- **ENEDIS**: Client/partenaire réseau électrique

---

## 🚨 **Points d'Attention pour Finalisation**

### **Performance**
- **69 process tables** → Risque surcharge
- Optimiser workflows longs (>5 étapes)

### **Intégration**
- Vérifier APIs 360SmartConnect
- Tester fail-over des workflows
- Valider synchronisation données

### **UX/UI**
- Simplifier navigation (91 tables)
- Grouper par métier/fonction
- Workflows utilisateur vs automatiques

### **Maintenance**
- Documenter règles métier complexes
- Traçabilité debugging workflows
- Formation utilisateurs sur exceptions

---

## 📝 **Questions Clés pour Finalisation**

1. **Quels workflows posent problème** en production ?
2. **Performance** des intégrations 360SC ?
3. **Formation utilisateurs** nécessaire ?
4. **Règles métier** spécifiques ENEDIS ?
5. **Gestion d'erreurs** workflows automatiques ?

---

**Taille totale doc**: 20MB → **Résumé**: <5KB (compatible tout LLM)  
**Usage**: Contexte pour assistance développement/debug/formation URRATS