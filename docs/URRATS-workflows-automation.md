# Workflows et Automatisation - URRATS

## Vue d'ensemble des Process

L'application URRATS contient de nombreux workflows automatisés via AppSheet (tables "Process for..."). 

### 🔄 **Workflows Principaux Identifiés**

## 1. Génération d'Ordres de Fabrication (OF)

### **GenerationOFPAC** (3 variantes)
- **Process Table**: 110-114 colonnes
- **Objectif**: Création automatique des ordres de fabrication pour PAC
- **Sorties**: 
  - Création de l'OF
  - Changement de statut vers "En Production"
  - Intégration 360SmartConnect

### **GenerationOFPAC-Multiple**
- **Spécificité**: Gestion de plusieurs OF simultanément
- **API Calls**: `creerOFPrincipalEtElec360sc`

### **GenerationOFPAC-TIPI&Principal**
- **Spécificité**: Création d'OF pour systèmes TIPI et Principal
- **API Calls**: `creerOFPrincipalEtTIPI360sc`

## 2. Génération de Bons de Livraison (BL)

### **GenerationBL - 1**
- **Process Table**: 110 colonnes
- **Étapes**:
  1. Création du BL
  2. PAC Disponible
  3. RAZ lien
  4. Génération PDF BL
  5. Récupération nom fichier
  6. RAZ Trigger

### **BL-PDF - 1**
- **Objectif**: Génération automatique des PDF de BL
- **Script**: `ExécuterScriptGénérationPDFBL`

## 3. Workflows de Traçabilité

### **FichePostePhotoDatamatrixEnveloppe**
- **Objectif**: Gestion des fiches de poste avec photos et datamatrix
- **Étapes**:
  1. New step (traitement initial)
  2. CallDecodeGS1 (décodage codes-barres GS1)
  3. New step 2 (finalisation)

### **Scannage et Codes-barres**
- **Tables dédiées**: 
  - `CodeBarreScanTMP` (18 colonnes)
  - `ScansGS1` (22 colonnes)
  - `ScanneurConfig` (18 colonnes)

## 4. Workflows de Communication

### **ProcessEnvoiARDetail** (2 variantes)
- **Objectif**: Envoi d'Accusés de Réception détaillés
- **Étapes**:
  1. Track 4.5 (suivi)
  2. trackAR (AR)
  3. trackmail (envoi email)
  4. RAZ Automation (remise à zéro)
  5. Changement statut: "MAIL AR OK"

### **EmailChargeAffaire**
- **Objectif**: Communication avec chargés d'affaires
- **Étapes**: trackmail → TrackEnvoi

### **ProcessCreationPAC**
- **Objectif**: Communication lors création PAC
- **Changement statut**: "PAC CREE"

## 5. Gestion Utilisateurs

### **User Activation Trigger - 1**
- **Workflow d'activation utilisateur**:
  1. Vérification existence utilisateur 360sc
  2. Génération nouvel ID si nécessaire
  3. Récupération ID
  4. Activation utilisateur

### **User Desactivation Trigger**
- **Workflow de désactivation utilisateur**
- **Action finale**: DesactiveUtilisateur

## 6. Gestion Ressources et OF en Masse

### **Creation de Ressources**
- **Workflow de création ressources**:
  1. Créer la ressource
  2. Récupérer le résultat

### **Création en masse des OF - 1**
- **Objectif**: Création massive d'ordres de fabrication
- **API Call**: "Créer les lignes OF via API"

### **Attribution du N OF - 1**
- **Workflow d'attribution numéro OF**:
  1. Définir le N° OF
  2. Nom de Fichier

## Architecture des Workflows

### **Patterns Communs**
1. **Process Table**: Table principale du workflow avec tous les champs nécessaires
2. **Output Tables**: Tables de sortie pour chaque étape
3. **API Integration**: Appels vers système 360SmartConnect
4. **Status Tracking**: Suivi d'état tout au long du process
5. **Email/Notifications**: Communication automatique

### **Intégrations Externes**
- **360SmartConnect**: ERP principal
- **ENEDIS**: Gestionnaire réseau électricité  
- **GS1/GIAI**: Standards de traçabilité industrielle
- **PDF Generation**: Génération automatique documents

### **Technologies Utilisées**
- **AppSheet Automation**: Workflows natifs
- **API Calls**: Intégrations système
- **Scripts**: Exécution de code personnalisé
- **Email/SMS**: Communications automatiques

## Recommandations pour Finalisation

1. **Cartographier** les dépendances entre workflows
2. **Tester** les points de défaillance potentiels
3. **Optimiser** les performances (trop de tables de process)
4. **Documenter** les règles métier spécifiques
5. **Valider** les intégrations API 360SmartConnect