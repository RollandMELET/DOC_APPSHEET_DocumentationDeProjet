# Résumé - Application URRATS

## Architecture des données

**BPU** (14 colonnes)
  - Colonnes clés: _RowNumber, Ref Interne - Prestation, Description/Catégorie, SousCategorie, Codet
**CatalogueGeneralObjetGenerique** (20 colonnes)
  - Colonnes clés: _RowNumber, ID_Produit, RefInterne, TypeDeComposant, TypeTraca
**DATATEC** (40 colonnes)
  - Colonnes clés: _RowNumber, ID, DescriptionCategorie, SousCategorie, TypeDeComposant
**CeQuOnCommandeADuhalde** (6 colonnes)
  - Colonnes clés: _RowNumber, RefInterne, Codet, Type, Nom
**CommandeENEDISCodet** (10 colonnes)
  - Colonnes clés: _RowNumber, ID, CMDREF, CMDCodetPosition, CMDCodet
**CommandeENEDISGeneral** (68 colonnes)
  - Colonnes clés: _RowNumber, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
**MouvementStockQT** (11 colonnes)
  - Colonnes clés: _RowNumber, ID_Mouvement, ID_Produit, Quantité, GIAI
**StockTransformateurHTBT** (31 colonnes)
  - Colonnes clés: _RowNumber, ID_TRANSFO, GIAI, CODET, Ref_Interne
**StockTableauxHTAUnitéFonctionnellesHTA** (22 colonnes)
  - Colonnes clés: _RowNumber, ID_TABLEAU, GIAI, CODET, Ref_Interne
**StockTableauBTTIPI** (19 colonnes)
  - Colonnes clés: _RowNumber, ID_TIPI, GIAI, CODET, Ref_Interne
**Fournisseur** (12 colonnes)
  - Colonnes clés: _RowNumber, FournisseurID, NomFournisseur, ContactPrincipal, EmailContact
**Amélioration Continue** (15 colonnes)
  - Colonnes clés: _RowNumber, AmeliorationID, DateConstat, AuteurConstat, TypeDemande
**Catalogue Fournisseur** (10 colonnes)
  - Colonnes clés: _RowNumber, Catalogue_Fournisseur_ID, ID_Produit, FournisseurID, Ref_Chez_Fournisseur
**PAC** (108 colonnes)
  - Colonnes clés: _RowNumber, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**Files** (7 colonnes)
  - Colonnes clés: _ID, Path, File, CreateTime, LastModifiedBy
**BL** (45 colonnes)
  - Colonnes clés: _RowNumber, ID_BL, BL_Numero, BL_360sc, Statut_BL
**CodeBarreScanTMP** (18 colonnes)
  - Colonnes clés: _RowNumber, Scan_ID, Code_Barre, Est_Valide, Remarques
**DATA FICHE DE POSTE DE PAC** (90 colonnes)
  - Colonnes clés: _RowNumber, FPOSTE-ID, GEN-FAB, DescriptinPoste-DP, PAC_Code_Barre_GS1
**ScanneurConfig** (18 colonnes)
  - Colonnes clés: _RowNumber, ConfigID, Nom, ScriptHTML, Description
**ScansGS1** (22 colonnes)
  - Colonnes clés: _RowNumber, ScanID, ImageScan, Status, ResultatComplet
**Users** (25 colonnes)
  - Colonnes clés: _RowNumber, User_Email, User_Role, User_Nom, User_Prénom
**Ressources** (22 colonnes)
  - Colonnes clés: _RowNumber, Ressource-ID, Ressource_Type, Resource_Nom, Commentaire
**PiecesBeton** (30 colonnes)
  - Colonnes clés: _RowNumber, PB_ID, PB_GTIN, PB_sGTIN, PB-Statut
**OF COULEUR** (28 colonnes)
  - Colonnes clés: _RowNumber, OFC_ID, PB_Type_REF, PB_sGTIN, OFC-STATUT
**Commandes OF** (10 colonnes)
  - Colonnes clés: _RowNumber, CommandeOF_ID, _SelectionPiece, PB_Type_REF, _SelectionCouleur
**Process for GenerationOFPAC Process Table** (110 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**Creation de l'OF Output** (108 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**ChangerDeStatutPourEnProd Output** (108 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**Process for GenerationBL - 1 Process Table** (110 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**Creation du BL Output** (108 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**PAC Disponible Output** (108 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**Process for BL-PDF - 1 Process Table** (49 colonnes)
  - Colonnes clés: Instance Id, ID_BL, BL_Numero, BL_360sc, Statut_BL
**RAZ lien Output** (45 colonnes)
  - Colonnes clés: Instance Id, ID_BL, BL_Numero, BL_360sc, Statut_BL
**ExécuterScriptGénérationPDFBL Output** (2 colonnes)
  - Colonnes clés: Instance Id, Output
**RecupNomFichier Output** (45 colonnes)
  - Colonnes clés: Instance Id, ID_BL, BL_Numero, BL_360sc, Statut_BL
**RAZ Trigger Output** (45 colonnes)
  - Colonnes clés: Instance Id, ID_BL, BL_Numero, BL_360sc, Statut_BL
**Process for GenerationOFPAC GAS Process Table** (111 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**Creation de l'OF Output 2** (108 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**GAS-PDF-for-AppSheet Output** (1 colonnes)
  - Colonnes clés: Instance Id
**ChangerDeStatutPourEnProd Output 2** (108 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**Process for FichePostePhotoDatamatrixEnveloppe Process Table** (93 colonnes)
  - Colonnes clés: Instance Id, FPOSTE-ID, GEN-FAB, DescriptinPoste-DP, PAC_Code_Barre_GS1
**New step Output** (90 colonnes)
  - Colonnes clés: Instance Id, FPOSTE-ID, GEN-FAB, DescriptinPoste-DP, PAC_Code_Barre_GS1
**CallDecodeGS1 Output** (2 colonnes)
  - Colonnes clés: Instance Id, Output
**New step 2 Output** (90 colonnes)
  - Colonnes clés: Instance Id, FPOSTE-ID, GEN-FAB, DescriptinPoste-DP, PAC_Code_Barre_GS1
**Process for  ProcessEnvoiARDetail Process Table** (73 colonnes)
  - Colonnes clés: Instance Id, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
**Track 4.5 Output** (68 colonnes)
  - Colonnes clés: Instance Id, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
**trackAR Output** (68 colonnes)
  - Colonnes clés: Instance Id, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
**trackmail Output** (68 colonnes)
  - Colonnes clés: Instance Id, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
**RAZ Automation Output** (68 colonnes)
  - Colonnes clés: Instance Id, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
**Chgnt de statut commande : MAIL AR OK Output** (68 colonnes)
  - Colonnes clés: Instance Id, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
**Process for GenerationOFPAC-Multiple Process Table** (114 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**Creation de l'OF Output 3** (108 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**creerOFPrincipalEtElec360sc Output** (2 colonnes)
  - Colonnes clés: Instance Id, Output
**Recup resultat Output** (108 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**en fonction du resultat Output** (2 colonnes)
  - Colonnes clés: Instance Id, Result
**recup les urls et les AvatarID des OF Output** (108 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**ChangerDeStatutPourEnProd Output 3** (108 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**Process for Creation de Ressources Process Table** (24 colonnes)
  - Colonnes clés: Instance Id, Ressource-ID, Ressource_Type, Resource_Nom, Commentaire
**creer la ressource Output** (2 colonnes)
  - Colonnes clés: Instance Id, Output
**recup resultat Output 2** (22 colonnes)
  - Colonnes clés: Instance Id, Ressource-ID, Ressource_Type, Resource_Nom, Commentaire
**Process for User Activation Trigger - 1 Process Table** (29 colonnes)
  - Colonnes clés: Instance Id, User_Email, User_Role, User_Nom, User_Prénom
**si l'utilisateur 360sc existe déjà Output** (2 colonnes)
  - Colonnes clés: Instance Id, Result
**GenerationNouvelIDUser360sc Output** (2 colonnes)
  - Colonnes clés: Instance Id, Output
**RecupID Output** (25 colonnes)
  - Colonnes clés: Instance Id, User_Email, User_Role, User_Nom, User_Prénom
**ActiverUtilisateur Output** (1 colonnes)
  - Colonnes clés: Instance Id
**Process for User desactivation Trigger Process Table** (26 colonnes)
  - Colonnes clés: Instance Id, User_Email, User_Role, User_Nom, User_Prénom
**DesactiveUtilisateur Output** (1 colonnes)
  - Colonnes clés: Instance Id
**Process for 1 - Création en masse des OF - 1 Process Table** (11 colonnes)
  - Colonnes clés: Instance Id, CommandeOF_ID, _SelectionPiece, PB_Type_REF, _SelectionCouleur
**Créer les lignes OF via API Output** (1 colonnes)
  - Colonnes clés: Instance Id
**Process for 1b - Attribution du N OF - 1 Process Table** (30 colonnes)
  - Colonnes clés: Instance Id, OFC_ID, PB_Type_REF, PB_sGTIN, OFC-STATUT
**Définir le N OF Output** (28 colonnes)
  - Colonnes clés: Instance Id, OFC_ID, PB_Type_REF, PB_sGTIN, OFC-STATUT
**Non de Fichier Output** (28 colonnes)
  - Colonnes clés: Instance Id, OFC_ID, PB_Type_REF, PB_sGTIN, OFC-STATUT
**Process for EmailChargeAffaire Process Table** (70 colonnes)
  - Colonnes clés: Instance Id, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
**trackmail Output 2** (68 colonnes)
  - Colonnes clés: Instance Id, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
**TrackEnvoi Output** (68 colonnes)
  - Colonnes clés: Instance Id, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
**Process for  ProcessCreationPAC Process Table** (71 colonnes)
  - Colonnes clés: Instance Id, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
**Track 4.5 Output 2** (68 colonnes)
  - Colonnes clés: Instance Id, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
**création du PAC Output** (68 colonnes)
  - Colonnes clés: Instance Id, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
**Chgnt de statut commande : PAC CREE Output** (68 colonnes)
  - Colonnes clés: Instance Id, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
**Process for GenerationOFPAC-TIPI&Principal Process Table** (114 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**Creation de l'OF Output 4** (108 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**creerOFPrincipalEtTIPI360sc Output** (2 colonnes)
  - Colonnes clés: Instance Id, Output
**Recup resultat Output 3** (108 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**en fonction du resultat Output 2** (2 colonnes)
  - Colonnes clés: Instance Id, Result
**recup les urls et les AvatarID des OF Output 2** (108 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**ChangerDeStatutPourEnProd Output 4** (108 colonnes)
  - Colonnes clés: Instance Id, PAC_ID, PAC_GTIN, PAC_sGTIN, PAC_RETOUR_360scID
**Process for  ProcessEnvoiARDetailSECOUR Process Table** (72 colonnes)
  - Colonnes clés: Instance Id, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
**Track 4.5 Output 3** (68 colonnes)
  - Colonnes clés: Instance Id, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
**trackAR Output 2** (68 colonnes)
  - Colonnes clés: Instance Id, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
**trackmail Output 3** (68 colonnes)
  - Colonnes clés: Instance Id, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO
**RAZ Automation Output 2** (68 colonnes)
  - Colonnes clés: Instance Id, CMDREF, CMDRefEnedis, CMDFichierCommande, CMDGDO

## Analyse rapide
- Nombre total de tables: 91
- Application: Système de gestion (basé sur les noms de tables)
