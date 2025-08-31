#!/bin/bash

# Script de mise à jour de la documentation URRATS
# Usage: ./update_docs.sh [chemin-vers-nouvelle-doc.html]

echo "🔄 Mise à jour documentation URRATS"

# Vérification des arguments
if [ $# -eq 0 ]; then
    echo "Usage: $0 <chemin-vers-documentation.html>"
    echo "Exemple: $0 '/Users/user/Downloads/URRATS Documentation.html'"
    exit 1
fi

HTML_FILE="$1"

# Vérification existence fichier
if [ ! -f "$HTML_FILE" ]; then
    echo "❌ Erreur: Fichier '$HTML_FILE' non trouvé"
    exit 1
fi

# Activation environnement virtuel
echo "📦 Activation environnement Python..."
source venv/bin/activate

# Vérification BeautifulSoup
python -c "import bs4" 2>/dev/null || {
    echo "📦 Installation BeautifulSoup..."
    pip install beautifulsoup4
}

# Extraction
echo "🔍 Extraction du contenu depuis: $(basename "$HTML_FILE")"
python tools/extract_appsheet_doc.py "$HTML_FILE" -o extracted

# Vérification succès
if [ $? -eq 0 ]; then
    echo "✅ Extraction réussie !"
    echo ""
    echo "📊 Statistiques:"
    echo "   - Tables identifiées: $(grep -c '^\*\*' extracted/URRATS-summary.md)"
    echo "   - Taille résumé LLM: $(wc -c < docs/URRATS-resume-executif-llm.md) octets"
    echo ""
    echo "📁 Fichiers mis à jour:"
    echo "   - extracted/URRATS-summary.md"
    echo "   - extracted/URRATS-tables.md"
    echo ""
    echo "💡 Utilisez 'docs/URRATS-resume-executif-llm.md' pour contexte LLM"
else
    echo "❌ Erreur lors de l'extraction"
    exit 1
fi

echo "🎉 Mise à jour terminée !"