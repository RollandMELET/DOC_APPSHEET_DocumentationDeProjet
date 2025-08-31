# Documentation AppSheet URRATS - Organisée pour LLM

## 🎯 **Problème Résolu**
La documentation AppSheet automatique de l'application URRATS faisait **20,4 MB** - impossible à utiliser avec des LLM (limites 1-8 MB). Ce projet structure et simplifie cette documentation pour la rendre utilisable.

## 📁 **Structure du Projet**

```
APPSHEET_Doc/
├── README.md                    # Ce fichier
├── tools/                       # Outils d'extraction
│   └── extract_appsheet_doc.py  # Script Python d'extraction
├── extracted/                   # Contenu extrait brut
│   ├── URRATS-summary.md       # Résumé technique généré
│   └── URRATS-tables.md        # Liste complète des tables
├── docs/                        # Documentation organisée
│   ├── URRATS-resume-executif-llm.md  # 🎯 RÉSUMÉ POUR LLM (3.2KB)
│   ├── URRATS-tables-principales.md   # Tables métier organisées
│   ├── URRATS-workflows-automation.md # Workflows et automatisation
│   └── URRATS-maintenance-evolution.md # 🔄 Guide maintenance complet
└── venv/                       # Environnement Python
```

## 🚀 **Usage Rapide**

### **Pour donner contexte à un LLM:**
```bash
# Utilisez ce fichier compact (3.2KB vs 20MB original)
cat docs/URRATS-resume-executif-llm.md
```

### **Pour analyse détaillée:**
```bash
# Tables principales avec explications métier
cat docs/URRATS-tables-principales.md

# Workflows et automatisation
cat docs/URRATS-workflows-automation.md

# Extraction complète
cat extracted/URRATS-summary.md
```

## 🔧 **Outils Disponibles**

### **Script d'extraction**
```bash
# Réextraire depuis un nouveau fichier HTML AppSheet
source venv/bin/activate
python tools/extract_appsheet_doc.py "chemin/vers/doc.html" -o extracted
```

### **Mise à jour rapide**
```bash
# Depuis la racine du projet
./update_docs.sh  # (à créer si nécessaire)
```

## 📊 **Contenu de l'Application URRATS**

### **Vue d'ensemble**
- **Secteur**: Industrie électrique (ENEDIS, transformateurs, tableaux)
- **Type**: MES (Manufacturing Execution System)  
- **91 tables** (22 métier + 69 automation/process)
- **Integration**: 360SmartConnect (ERP)
- **Standards**: GS1, GIAI (traçabilité industrielle)

### **Tables Principales**
- **BPU**: Bordereau prix unitaires
- **PAC**: Postes d'assemblage composants (108 colonnes!)
- **CommandeENEDISGeneral**: Commandes réseau électrique
- **Stock*** : Gestion stock (transformateurs, tableaux, etc.)
- **Users, Fournisseur, Ressources**: Gestion

### **Automatisation**
- **69 workflows automatisés** via AppSheet
- **APIs 360SmartConnect** pour intégration ERP
- **Génération automatique** OF, BL, PDF
- **Traçabilité complète** GS1/DataMatrix

## 💡 **Cas d'Usage**

### **1. Assistance LLM pour développement**
```
Prompt: "Voici la documentation de mon app URRATS: [coller resume-executif-llm.md]
Question: Comment optimiser les workflows de génération d'OF ?"
```

### **2. Formation équipe**
- `URRATS-tables-principales.md` → Compréhension métier
- `URRATS-workflows-automation.md` → Process automatisés
- `URRATS-resume-executif-llm.md` → Vue d'ensemble rapide

### **3. Debug/Maintenance**
- Structure données dans `extracted/URRATS-tables.md`
- Process détaillés dans `URRATS-workflows-automation.md`
- Vue globale dans `URRATS-resume-executif-llm.md`

## 🔄 **Mise à Jour**

### **Mise à Jour Rapide**
```bash
# Script automatisé (recommandé)
./tools/update_docs.sh "/Users/rollandmelet/Downloads/URRATS Documentation.html"

# Ou extraction manuelle
python tools/extract_appsheet_doc.py "nouvelle-doc.html" -o extracted
```

### **Documentation Complète de Maintenance**
📖 **[Guide Complet: docs/URRATS-maintenance-evolution.md](docs/URRATS-maintenance-evolution.md)**

- 📅 Calendrier de maintenance (hebdomadaire/mensuel/trimestriel)
- 🔧 Processus détaillés de mise à jour
- ✅ Checklists de validation
- 🚨 Résolution de problèmes
- 📈 Évolutions futures du système

## 📈 **Métriques**

- **Original**: 20,4 MB (inutilisable LLM)
- **Résumé LLM**: 5 KB (✅ compatible)
- **Doc complète organisée**: ~50 KB total
- **Temps extraction**: ~30 secondes
- **Tables identifiées**: 91/91 (100%)

## 🎯 **Prochaines Étapes Suggérées**

1. **Tester** les workflows critiques en production
2. **Optimiser** les 69 process tables (trop nombreuses?)  
3. **Documenter** les règles métier spécifiques ENEDIS
4. **Former** les utilisateurs sur les exceptions
5. **Valider** les intégrations API 360SmartConnect

---

**Objectif atteint**: Documentation AppSheet massive → Ressources utilisables par LLM pour finaliser l'application URRATS ✅