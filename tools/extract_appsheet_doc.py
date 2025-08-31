#!/usr/bin/env python3
"""
Script d'extraction de documentation AppSheet
Extrait et organise le contenu d'un fichier HTML AppSheet volumineux
"""

import re
import os
from bs4 import BeautifulSoup
import argparse
from pathlib import Path

class AppSheetDocExtractor:
    def __init__(self, html_file_path):
        self.html_file_path = html_file_path
        self.soup = None
        self.extracted_content = {
            'tables': {},
            'views': {},
            'actions': {},
            'workflows': {},
            'security': {},
            'formulas': {},
            'app_info': {}
        }
    
    def load_html(self):
        """Charge le fichier HTML"""
        print(f"Chargement du fichier: {self.html_file_path}")
        with open(self.html_file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        self.soup = BeautifulSoup(content, 'html.parser')
        print(f"Fichier chargé: {len(content)} caractères")
    
    def extract_app_title(self):
        """Extrait le titre de l'application"""
        title_section = self.soup.find('section', class_='cta')
        if title_section:
            h2 = title_section.find('h2')
            if h2:
                return h2.get_text().strip()
        return "URRATS"
    
    def extract_tables_info(self):
        """Extrait les informations sur les tables"""
        tables = {}
        
        # Recherche de tous les éléments h3 avec des IDs de colonnes
        all_h3_elements = self.soup.find_all('h3', id=re.compile(r'table.*_Schema_col'))
        
        # Groupe les colonnes par table
        tables_columns = {}
        for h3 in all_h3_elements:
            h3_id = h3.get('id', '')
            col_text = h3.get_text().strip()
            
            # Extrait le nom de la table de l'ID 
            # Formats possibles: table__Per User Settings_Schema_col0, table_BPU_Schema_col0
            table_match = re.search(r'table_?([^_]+(?:_[^_]+)*?)_Schema_col\d+', h3_id)
            
            if table_match:
                table_name = table_match.group(1)
                # Nettoie le nom de la table
                table_name = table_name.replace('__', '').replace('_', ' ').strip()
                
                # Extrait les infos de la colonne
                col_match = re.search(r'Column (\d+):\s*(.+)', col_text)
                if col_match:
                    col_number = int(col_match.group(1))
                    col_name = col_match.group(2).strip()
                    
                    if table_name not in tables_columns:
                        tables_columns[table_name] = []
                    
                    tables_columns[table_name].append({
                        'number': col_number,
                        'name': col_name,
                        'id': h3_id
                    })
        
        # Organise et trie les colonnes par table
        for table_name, columns in tables_columns.items():
            # Trie par numéro de colonne
            columns.sort(key=lambda x: x['number'])
            
            tables[table_name] = {
                'columns': columns,
                'column_count': len(columns)
            }
        
        return tables
    
    def extract_views_info(self):
        """Extrait les informations sur les vues"""
        views = {}
        
        # Recherche des sections de vues (patterns typiques AppSheet)
        view_elements = self.soup.find_all(['h2', 'h3', 'h4'], string=re.compile(r'View|Vue|Display', re.IGNORECASE))
        
        for element in view_elements:
            view_name = element.get_text().strip()
            views[view_name] = {
                'type': 'view',
                'element_tag': element.name
            }
        
        return views
    
    def extract_actions_info(self):
        """Extrait les informations sur les actions"""
        actions = {}
        
        # Recherche des sections d'actions
        action_elements = self.soup.find_all(['h2', 'h3', 'h4'], string=re.compile(r'Action|Workflow|Button', re.IGNORECASE))
        
        for element in action_elements:
            action_name = element.get_text().strip()
            actions[action_name] = {
                'type': 'action',
                'element_tag': element.name
            }
        
        return actions
    
    def extract_all_sections(self):
        """Extrait toutes les sections identifiées"""
        print("Extraction des sections...")
        
        # Titre de l'app
        app_title = self.extract_app_title()
        self.extracted_content['app_info']['title'] = app_title
        print(f"Application: {app_title}")
        
        # Tables
        tables = self.extract_tables_info()
        self.extracted_content['tables'] = tables
        print(f"Tables trouvées: {len(tables)}")
        if tables:
            print(f"  -> Tables: {', '.join(tables.keys())}")
        
        # Vues  
        views = self.extract_views_info()
        self.extracted_content['views'] = views
        print(f"Vues trouvées: {len(views)}")
        
        # Actions
        actions = self.extract_actions_info()
        self.extracted_content['actions'] = actions  
        print(f"Actions trouvées: {len(actions)}")
        
        return self.extracted_content
    
    def save_markdown_files(self, output_dir):
        """Sauvegarde le contenu extrait en fichiers Markdown"""
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        # Fichier des tables
        tables_md = self.generate_tables_markdown()
        with open(output_path / 'URRATS-tables.md', 'w', encoding='utf-8') as f:
            f.write(tables_md)
        
        # Résumé général
        summary_md = self.generate_summary_markdown()
        with open(output_path / 'URRATS-summary.md', 'w', encoding='utf-8') as f:
            f.write(summary_md)
        
        print(f"Fichiers sauvegardés dans: {output_path}")
    
    def generate_tables_markdown(self):
        """Génère le markdown pour les tables"""
        md = f"# Tables - {self.extracted_content['app_info']['title']}\n\n"
        
        tables = self.extracted_content['tables']
        md += f"## Vue d'ensemble\n\nL'application contient {len(tables)} tables:\n\n"
        
        for table_name, table_info in tables.items():
            md += f"### Table: {table_name}\n\n"
            md += f"**Nombre de colonnes:** {table_info['column_count']}\n\n"
            md += "| # | Nom de la colonne |\n|---|---|\n"
            
            for col in table_info['columns']:
                md += f"| {col['number']} | {col['name']} |\n"
            md += "\n"
        
        return md
    
    def generate_summary_markdown(self):
        """Génère un résumé compact pour contexte LLM"""
        app_title = self.extracted_content['app_info']['title']
        tables = self.extracted_content['tables']
        
        md = f"# Résumé - Application {app_title}\n\n"
        md += "## Architecture des données\n\n"
        
        for table_name, table_info in tables.items():
            md += f"**{table_name}** ({table_info['column_count']} colonnes)\n"
            key_columns = [col['name'] for col in table_info['columns'][:5]]  # Premières colonnes
            md += f"  - Colonnes clés: {', '.join(key_columns)}\n"
        
        md += "\n## Analyse rapide\n"
        md += f"- Nombre total de tables: {len(tables)}\n"
        md += f"- Application: Système de gestion (basé sur les noms de tables)\n"
        
        return md

def main():
    parser = argparse.ArgumentParser(description='Extrait la documentation AppSheet')
    parser.add_argument('html_file', help='Chemin vers le fichier HTML de documentation')
    parser.add_argument('-o', '--output', default='extracted', help='Dossier de sortie')
    
    args = parser.parse_args()
    
    extractor = AppSheetDocExtractor(args.html_file)
    extractor.load_html()
    extractor.extract_all_sections()
    extractor.save_markdown_files(args.output)

if __name__ == '__main__':
    main()