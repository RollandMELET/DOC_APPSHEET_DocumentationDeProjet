# 🚀 Guide Rapide - Documentation URRATS

## 📍 **Fichiers Essentiels (Chemins Complets)**

### **🎯 UTILISATION IMMÉDIATE**
```bash
# RÉSUMÉ POUR LLM (3.2KB - LE PLUS IMPORTANT !)
/Users/rollandmelet/Développement/Projets/APPSHEET_Doc/docs/URRATS-resume-executif-llm.md

# ARCHITECTURE DÉTAILLÉE
/Users/rollandmelet/Développement/Projets/APPSHEET_Doc/docs/URRATS-tables-principales.md

# WORKFLOWS & AUTOMATISATION
/Users/rollandmelet/Développement/Projets/APPSHEET_Doc/docs/URRATS-workflows-automation.md
```

### **🔧 MAINTENANCE & ÉVOLUTION**
```bash
# GUIDE COMPLET DE MAINTENANCE  
/Users/rollandmelet/Développement/Projets/APPSHEET_Doc/docs/URRATS-maintenance-evolution.md

# SCRIPT DE MISE À JOUR AUTOMATIQUE
/Users/rollandmelet/Développement/Projets/APPSHEET_Doc/tools/update_docs.sh

# DOCUMENTATION GÉNÉRALE DU PROJET
/Users/rollandmelet/Développement/Projets/APPSHEET_Doc/README.md
```

## ⚡ **Actions Rapides**

### **UTILISER AVEC LLM**
```bash
# 1. Copier le contenu de ce fichier :
cat /Users/rollandmelet/Développement/Projets/APPSHEET_Doc/docs/URRATS-resume-executif-llm.md

# 2. Coller dans votre LLM (Claude, GPT, etc.) avec votre question
```

### **METTRE À JOUR LA DOCUMENTATION**
```bash
# Aller au projet
cd /Users/rollandmelet/Développement/Projets/APPSHEET_Doc

# Lancer mise à jour (après export AppSheet)
./tools/update_docs.sh "/Users/rollandmelet/Downloads/URRATS Documentation.html"
```

### **EXPLORER LA DOCUMENTATION**
```bash
# Vue d'ensemble du projet
cat README.md

# Architecture URRATS détaillée  
cat docs/URRATS-tables-principales.md

# Processus de maintenance
cat docs/URRATS-maintenance-evolution.md
```

## 📚 **Documentation Disponible**

| Fichier | Usage | Taille | Audience |
|---------|-------|--------|----------|
| `URRATS-resume-executif-llm.md` | 🎯 Contexte LLM | 3.2KB | **Développeur** |
| `URRATS-tables-principales.md` | 📊 Architecture | ~15KB | **Équipe métier** |
| `URRATS-workflows-automation.md` | ⚙️ Processus | ~12KB | **Équipe technique** |
| `URRATS-maintenance-evolution.md` | 🔧 Maintenance | ~8KB | **Administrateur** |
| `README.md` | 📖 Vue générale | ~6KB | **Tous** |

## 🔄 **Fréquence d'Usage**

### **QUOTIDIEN/DÉVELOPPEMENT**
- `URRATS-resume-executif-llm.md` → Contexte pour LLM

### **HEBDOMADAIRE/MAINTENANCE**  
- `update_docs.sh` → Mise à jour documentation
- `URRATS-maintenance-evolution.md` → Guide maintenance

### **MENSUEL/FORMATION**
- `URRATS-tables-principales.md` → Compréhension architecture
- `URRATS-workflows-automation.md` → Formation process

### **AU BESOIN**
- `README.md` → Vue d'ensemble projet
- `extracted/` → Données brutes extraites

---

## 🎯 **Raccourcis Essentiels**

```bash
# Répertoire projet
cd /Users/rollandmelet/Développement/Projets/APPSHEET_Doc

# Contexte LLM (commande la plus importante !)
cat docs/URRATS-resume-executif-llm.md

# Mise à jour rapide
./tools/update_docs.sh "$NEW_HTML_FILE"

# Tout voir
ls -la docs/
```

**Mission accomplie : Documentation AppSheet 20MB → Ressources utilisables pour LLM ! 🎉**