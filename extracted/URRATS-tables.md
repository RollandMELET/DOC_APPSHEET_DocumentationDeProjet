# Tables - URRATS

## Vue d'ensemble

L'application contient 91 tables:

### Table: BPU

**Nombre de colonnes:** 14

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | Ref Interne - Prestation |
| 3 | Description/Catégorie |
| 4 | SousCategorie |
| 5 | Codet |
| 6 | Libellé |
| 7 | LibelleSimplifié |
| 8 | Commentaire à effacer |
| 9 | QUESTION |
| 10 | Volume estimatif non contractuel |
| 11 | Prix pallier 1 |
| 12 | Prix pallier 2 |
| 13 | Prix pallier 3 |
| 14 | Current_User_Role_V |

### Table: CatalogueGeneralObjetGenerique

**Nombre de colonnes:** 20

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | ID_Produit |
| 3 | RefInterne |
| 4 | TypeDeComposant |
| 5 | TypeTraca |
| 6 | Unité |
| 7 | CODET |
| 8 | METIER |
| 9 | Famille |
| 10 | Nom |
| 11 | LibelleSimplifié |
| 12 | GTIN |
| 13 | Description |
| 14 | Commentaire |
| 15 | RefInterne&Nom |
| 16 | Stock_Actuel |
| 17 | Related MouvementStockQTs |
| 18 | Related Catalogue_Fournisseurs |
| 19 | Current_User_Role_V |
| 20 | Related Commandes_OFs |

### Table: DATATEC

**Nombre de colonnes:** 40

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | ID |
| 3 | DescriptionCategorie |
| 4 | SousCategorie |
| 5 | TypeDeComposant |
| 6 | TypeDeTraca |
| 7 | METIER |
| 8 | UNITE |
| 9 | MouvementStock |
| 10 | PLATEFORME-SERVAL |
| 11 | CMDType |
| 12 | InterlocuteurServal |
| 13 | CMDSignataire |
| 14 | Famille |
| 15 | EtatStock |
| 16 | CommandeStatuts |
| 17 | PAC_Statuts |
| 18 | Fabricant |
| 19 | Modèle |
| 20 | Tableau BT Fabricant |
| 21 | Tableau BT Nbre de départ installés |
| 22 | AmeliorationTypeDemande |
| 23 | AmeliorationConcerne |
| 24 | AmeliorationStatut |
| 25 | Statut_BL |
| 26 | PAC_PRIO_TYPE |
| 27 | DP-MODEL |
| 28 | LHB-LHTA |
| 29 | LHB-LBT |
| 30 | ILD-FAB |
| 31 | ILD-TYPE |
| 32 | TFO-POWER |
| 33 | TFO-PV |
| 34 | TFO-PC |
| 35 | TBT-NB_DEP |
| 36 | DP-GSTATUT |
| 37 | StatutSection |
| 38 | RefPiecePourPeinture |
| 39 | OFC-STATUT |
| 40 | Current_User_Role_V |

### Table: CeQuOnCommandeADuhalde

**Nombre de colonnes:** 6

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | RefInterne |
| 3 | Codet |
| 4 | Type |
| 5 | Nom |
| 6 | Current_User_Role_V |

### Table: CommandeENEDISCodet

**Nombre de colonnes:** 10

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | ID |
| 3 | CMDREF |
| 4 | CMDCodetPosition |
| 5 | CMDCodet |
| 6 | CMDCodetNom |
| 7 | CMDCodetQuantity |
| 8 | CMDCodetUnitPrice |
| 9 | CMDCodetTotlaLinePrice |
| 10 | Current_User_Role_V |

### Table: CommandeENEDISGeneral

**Nombre de colonnes:** 68

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |

### Table: MouvementStockQT

**Nombre de colonnes:** 11

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | ID_Mouvement |
| 3 | ID_Produit |
| 4 | Quantité |
| 5 | GIAI |
| 6 | Emplacement |
| 7 | Type_Mouvement |
| 8 | Date de Mouvement |
| 9 | Qui |
| 10 | Commentaire |
| 11 | Current_User_Role_V |

### Table: StockTransformateurHTBT

**Nombre de colonnes:** 31

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | ID_TRANSFO |
| 3 | GIAI |
| 4 | CODET |
| 5 | Ref_Interne |
| 6 | Puissance |
| 7 | Designation |
| 8 | Fournisseur |
| 9 | GTIN_Si_Neuf |
| 10 | Numero_Serie |
| 11 | Annee_Fabrication |
| 12 | Pertes_A_Vide |
| 13 | Pertes_A_Vide_Valeur_W |
| 14 | Pertes_En_Charge |
| 15 | Pertes_En_Charge_Valeur_W |
| 16 | Numero_Commande_ENEDIS |
| 17 | Date_de_reception |
| 18 | Etat_Commande |
| 19 | Numero_Transfo_HTA_BT_ENEDIS_Origine |
| 20 | Numero_Transfo_HTA_BT_ENEDIS_Integre |
| 21 | Date_Reception |
| 22 | Transfo_Cde_HA |
| 23 | Trigger |
| 24 | Emplacement |
| 25 | Type_Mouvement |
| 26 | Date de Mouvement |
| 27 | Qui |
| 28 | Commentaire |
| 29 | RefAffaireDuhalde |
| 30 | NumeroSeriePAC |
| 31 | Current_User_Role_V |

### Table: StockTableauxHTAUnitéFonctionnellesHTA

**Nombre de colonnes:** 22

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | ID_TABLEAU |
| 3 | GIAI |
| 4 | CODET |
| 5 | Ref_Interne |
| 6 | Designation |
| 7 | Fabricant |
| 8 | Modele |
| 9 | Modele_Autre |
| 10 | GTIN_Si_Neuf |
| 11 | Numero_Serie |
| 12 | Annee_De_Construction |
| 13 | Date_Installation |
| 14 | Date_De_Reception |
| 15 | Numero_Commande_ENEDIS |
| 16 | Etat_Commande |
| 17 | Designation_16 |
| 18 | NumCelluleHTAOrigine |
| 19 | NumCelluleHTAIntegre |
| 20 | RefAffaireDuhalde |
| 21 | NumeroSeriePAC |
| 22 | Current_User_Role_V |

### Table: StockTableauBTTIPI

**Nombre de colonnes:** 19

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | ID_TIPI |
| 3 | GIAI |
| 4 | CODET |
| 5 | Ref_Interne |
| 6 | Designation |
| 7 | AnneeConstruction |
| 8 | DateInstallation |
| 9 | Fabricant |
| 10 | FabricantAutre |
| 11 | TypeTableau |
| 12 | NbreDepartIntensite |
| 13 | NbreDepartInstalles |
| 14 | EntraxesFusibles |
| 15 | GTINSiNeuf |
| 16 | NumeroSerie |
| 17 | NoCommandeENEDIS |
| 18 | EtatCommande |
| 19 | Current_User_Role_V |

### Table: Fournisseur

**Nombre de colonnes:** 12

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | FournisseurID |
| 3 | NomFournisseur |
| 4 | ContactPrincipal |
| 5 | EmailContact |
| 6 | TelephoneContact |
| 7 | AdresseFournisseur |
| 8 | Siret/Siren |
| 9 | SiteWebFournisseur |
| 10 | NotesFournisseur |
| 11 | Related Catalogue_Fournisseurs |
| 12 | Current_User_Role_V |

### Table: Amélioration Continue

**Nombre de colonnes:** 15

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | AmeliorationID |
| 3 | DateConstat |
| 4 | AuteurConstat |
| 5 | TypeDemande |
| 6 | Concerne |
| 7 | DescriptionDetaillee |
| 8 | Image |
| 9 | Statut |
| 10 | DateChangementStatut |
| 11 | CommentaireSuivi |
| 12 | ResolutionProposee |
| 13 | DateResolution |
| 14 | AuteurResolution |
| 15 | Current_User_Role_V |

### Table: Catalogue Fournisseur

**Nombre de colonnes:** 10

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | Catalogue_Fournisseur_ID |
| 3 | ID_Produit |
| 4 | FournisseurID |
| 5 | Ref_Chez_Fournisseur |
| 6 | Nom_Produit_Chez_Fournisseur |
| 7 | Prix_achat_Unitaire_EHT |
| 8 | Qt_Mini_Achat |
| 9 | DelaisLivraisonEnJour |
| 10 | Current_User_Role_V |

### Table: PAC

**Nombre de colonnes:** 108

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |

### Table: Files

**Nombre de colonnes:** 7

| # | Nom de la colonne |
|---|---|
| 1 | _ID |
| 2 | Path |
| 3 | File |
| 4 | CreateTime |
| 5 | LastModifiedBy |
| 6 | MimeType |
| 7 | Current_User_Role_V |

### Table: BL

**Nombre de colonnes:** 45

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | ID_BL |
| 3 | BL_Numero |
| 4 | BL_360sc |
| 5 | Statut_BL |
| 6 | BL_Date |
| 7 | CommandeClient_Numero |
| 8 | Client_Nom |
| 9 | Client_Adresse |
| 10 | Livraison_Nom_Site |
| 11 | Livraison_Adresse |
| 12 | RefClient_Affaire |
| 13 | ReferenceClient_CMR |
| 14 | ReferenceClient_CodeGDO |
| 15 | ReferenceClient_NomPoste |
| 16 | Contact_ChargeAffaires_Nom |
| 17 | Contact_ChargeAffaires_Tel |
| 18 | Contact_Receptionnaire_Nom |
| 19 | Contact_Receptionnaire_Tel |
| 20 | PAC_ID |
| 21 | PAC_Serial |
| 22 | PAC_Poids |
| 23 | Enveloppe_Serial |
| 24 | BL_Commentaire |
| 25 | Lien_PDF_BL_Emis |
| 26 | BL_Reception_Date |
| 27 | BL_Reception_heure |
| 28 | BL_Reception_GPS |
| 29 | BL_Reception_Valdidee |
| 30 | BL_Reception_Nom_Signataire |
| 31 | Lien_PDF_BL_Validé |
| 32 | CreationDateTime |
| 33 | CreationUser |
| 34 | CreationDevice |
| 35 | EditCount |
| 36 | EditDateTime |
| 37 | EditUser |
| 38 | EditDevice |
| 39 | Update |
| 40 | Automation_Trigger |
| 41 | Automation_Tracking |
| 42 | Form_Type |
| 43 | Temp1 |
| 44 | BL_Numero_Formatted |
| 45 | Current_User_Role_V |

### Table: CodeBarreScanTMP

**Nombre de colonnes:** 18

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | Scan_ID |
| 3 | Code_Barre |
| 4 | Est_Valide |
| 5 | Remarques |
| 6 | CreationDateTime |
| 7 | CreationUser |
| 8 | CreationDevice |
| 9 | EditCount |
| 10 | EditDateTime |
| 11 | EditUser |
| 12 | EditDevice |
| 13 | Update |
| 14 | Automation_Trigger |
| 15 | Automation_Tracking |
| 16 | Form_Type |
| 17 | Temp1 |
| 18 | Current_User_Role_V |

### Table: DATA FICHE DE POSTE DE PAC

**Nombre de colonnes:** 90

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | FPOSTE-ID |
| 3 | GEN-FAB |
| 4 | DescriptinPoste-DP |
| 5 | PAC_Code_Barre_GS1 |
| 6 | DP-REF |
| 7 | DP-GDO |
| 8 | DP-NOM |
| 9 | DP-MODEL |
| 10 | DP-GSTATUT |
| 11 | DP-SSTATUT |
| 12 | Enveloppe |
| 13 | ENV-PhotoDataMatrix |
| 14 | ENV-DataMatrix |
| 15 | ENV-SERIAL |
| 16 | ENV-SSTATUT |
| 17 | LiaisonHTAetBT |
| 18 | LHB-LHTA |
| 19 | LHB-LBT |
| 20 | LHB-LBTA |
| 21 | LHB-SSTATUT |
| 22 | TabHTA |
| 23 | THTA-GIAI |
| 24 | THTA-Y_BUILD |
| 25 | THTA-D_INSTALL |
| 26 | THTA-FAB |
| 27 | THTA-MODEL |
| 28 | THTA-MODEL-A |
| 29 | THTA-GTINO1 |
| 30 | THTA-SERIAL |
| 31 | THTA-SSTATUT |
| 32 | IndicateurDeDefaut-ILD |
| 33 | ILD-GIAI |
| 34 | ILD-Y_BUILD |
| 35 | ILD-D_INSTALL |
| 36 | ILD-FAB |
| 37 | ILD-MOD |
| 38 | ILD-TYPE |
| 39 | ILD-TYPE-A |
| 40 | ILD-SSTATUT |
| 41 | Transfo |
| 42 | TFO-GIAI |
| 43 | TFO-POWER |
| 44 | TFO-POWER-A |
| 45 | TFO-FAB |
| 46 | TFO-SERIAL |
| 47 | TFO-GTIN |
| 48 | TFO-Y_BUILD |
| 49 | TFO-PV |
| 50 | TFO-PVV |
| 51 | TFO-PC |
| 52 | TFO-PCV |
| 53 | TFO-SSTATUT |
| 54 | TableauBT |
| 55 | TBT-GIAI |
| 56 | TBT-GTIN01 |
| 57 | TBT-Serial21 |
| 58 | TBT-Y_BUILD |
| 59 | TBT-D_INSTALL |
| 60 | TBT-FAB |
| 61 | TBT-FAB-A |
| 62 | TBT-TYPE |
| 63 | TBT-NB_DEP |
| 64 | TBT-NB_DEP_INST |
| 65 | TBT-ENT_FUS |
| 66 | TBT-SSTATUT |
| 67 | FichierFichePoste |
| 68 | headers |
| 69 | params |
| 70 | query |
| 71 | body |
| 72 | webhookUrl |
| 73 | executionMode |
| 74 | CreationDateTime |
| 75 | CreationUser |
| 76 | CreationDevice |
| 77 | EditCount |
| 78 | EditDateTime |
| 79 | EditUser |
| 80 | EditDevice |
| 81 | Update |
| 82 | Automation_Trigger |
| 83 | Automation_Tracking |
| 84 | Form_Type |
| 85 | Temp1 |
| 86 | DP-GTIN_V |
| 87 | DP-sGTIN_V |
| 88 | Related_PAC_V |
| 89 | ENV_AI_Pairs |
| 90 | Current_User_Role_V |

### Table: ScanneurConfig

**Nombre de colonnes:** 18

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | ConfigID |
| 3 | Nom |
| 4 | ScriptHTML |
| 5 | Description |
| 6 | CreationDateTime |
| 7 | CreationUser |
| 8 | CreationDevice |
| 9 | EditCount |
| 10 | EditDateTime |
| 11 | EditUser |
| 12 | EditDevice |
| 13 | Update |
| 14 | Automation_Trigger |
| 15 | Automation_Tracking |
| 16 | Form_Type |
| 17 | Temp1 |
| 18 | Current_User_Role_V |

### Table: ScansGS1

**Nombre de colonnes:** 22

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | ScanID |
| 3 | ImageScan |
| 4 | Status |
| 5 | ResultatComplet |
| 6 | CodeBarre_Brut |
| 7 | Elements_GS1 |
| 8 | TraitementWebhook |
| 9 | CreationDateTime |
| 10 | CreationUser |
| 11 | CreationDevice |
| 12 | EditCount |
| 13 | EditDateTime |
| 14 | EditUser |
| 15 | EditDevice |
| 16 | Update |
| 17 | Automation_Trigger |
| 18 | Automation_Tracking |
| 19 | Form_Type |
| 20 | Temp1 |
| 21 | ImageScan_Thumbnail_V |
| 22 | Current_User_Role_V |

### Table: Users

**Nombre de colonnes:** 25

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | User_Email |
| 3 | User_Role |
| 4 | User_Nom |
| 5 | User_Prénom |
| 6 | Actif |
| 7 | Avatar |
| 8 | UserID360sc |
| 9 | Mc360scConnection |
| 10 | Commentaire |
| 11 | Dernière_Connexion |
| 12 | CreationDateTime |
| 13 | CreationUser |
| 14 | CreationDevice |
| 15 | EditCount |
| 16 | EditDateTime |
| 17 | EditUser |
| 18 | EditDevice |
| 19 | Update |
| 20 | Automation_Trigger |
| 21 | Automation_Tracking |
| 22 | Form_Type |
| 23 | Temp1 |
| 24 | Current_User_Role_V |
| 25 | UserQR-CodeConnection_V |

### Table: Ressources

**Nombre de colonnes:** 22

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | Ressource-ID |
| 3 | Ressource_Type |
| 4 | Resource_Nom |
| 5 | Commentaire |
| 6 | Actif |
| 7 | ID360sc |
| 8 | Dernière_Connexion |
| 9 | CreationDateTime |
| 10 | CreationUser |
| 11 | CreationDevice |
| 12 | EditCount |
| 13 | EditDateTime |
| 14 | EditUser |
| 15 | EditDevice |
| 16 | Update |
| 17 | Automation_Trigger |
| 18 | Automation_Tracking |
| 19 | Form_Type |
| 20 | Temp1 |
| 21 | QR-Code_Ressource_V |
| 22 | AffichePDF_V |

### Table: PiecesBeton

**Nombre de colonnes:** 30

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | PB_ID |
| 3 | PB_GTIN |
| 4 | PB_sGTIN |
| 5 | PB-Statut |
| 6 | PB_RETOUR_360scID |
| 7 | PB_RETOUR_360scID_OK |
| 8 | PB-PC1_VerifMoule |
| 9 | PB-PC2_VerifAccastillage |
| 10 | PC3 |
| 11 | PC4 |
| 12 | PC5 |
| 13 | PC5Bis |
| 14 | PA |
| 15 | Date_OF |
| 16 | N_OF |
| 17 | COUNT_OF |
| 18 | FichierPDFOF |
| 19 | CreationDateTime |
| 20 | CreationUser |
| 21 | CreationDevice |
| 22 | EditCount |
| 23 | EditDateTime |
| 24 | EditUser |
| 25 | EditDevice |
| 26 | Update |
| 27 | Automation_Trigger |
| 28 | Automation_Tracking |
| 29 | Form_Type |
| 30 | Temp1 |

### Table: OF COULEUR

**Nombre de colonnes:** 28

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | OFC_ID |
| 3 | PB_Type_REF |
| 4 | PB_sGTIN |
| 5 | OFC-STATUT |
| 6 | PAC_Couleur_REF |
| 7 | PAC_Couleur_AUTRE |
| 8 | Date_OF |
| 9 | DateLimiteProd |
| 10 | N_OF |
| 11 | COUNT_OF |
| 12 | FichierPDFOF |
| 13 | CreationDateTime |
| 14 | CreationUser |
| 15 | CreationDevice |
| 16 | EditCount |
| 17 | EditDateTime |
| 18 | EditUser |
| 19 | EditDevice |
| 20 | Update |
| 21 | Automation_Trigger |
| 22 | Automation_Tracking |
| 23 | Form_Type |
| 24 | Temp1 |
| 25 | _libéléPieceBéton_V |
| 26 | _CODETCouleur_V |
| 27 | _libéléCouleur_V |
| 28 | _OF-Couleur-File_V |

### Table: Commandes OF

**Nombre de colonnes:** 10

| # | Nom de la colonne |
|---|---|
| 1 | _RowNumber |
| 2 | CommandeOF_ID |
| 3 | _SelectionPiece |
| 4 | PB_Type_REF |
| 5 | _SelectionCouleur |
| 6 | PAC_Couleur_REF |
| 7 | PAC_Couleur_AUTRE |
| 8 | Nombre_A_Creer |
| 9 | DateLimiteProd |
| 10 | Timestamp |

### Table: Process for GenerationOFPAC Process Table

**Nombre de colonnes:** 110

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |
| 109 | Creation de l'OF |
| 110 | ChangerDeStatutPourEnProd |

### Table: Creation de l'OF Output

**Nombre de colonnes:** 108

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |

### Table: ChangerDeStatutPourEnProd Output

**Nombre de colonnes:** 108

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |

### Table: Process for GenerationBL - 1 Process Table

**Nombre de colonnes:** 110

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |
| 109 | Creation du BL |
| 110 | PAC Disponible |

### Table: Creation du BL Output

**Nombre de colonnes:** 108

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |

### Table: PAC Disponible Output

**Nombre de colonnes:** 108

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |

### Table: Process for BL-PDF - 1 Process Table

**Nombre de colonnes:** 49

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | ID_BL |
| 3 | BL_Numero |
| 4 | BL_360sc |
| 5 | Statut_BL |
| 6 | BL_Date |
| 7 | CommandeClient_Numero |
| 8 | Client_Nom |
| 9 | Client_Adresse |
| 10 | Livraison_Nom_Site |
| 11 | Livraison_Adresse |
| 12 | RefClient_Affaire |
| 13 | ReferenceClient_CMR |
| 14 | ReferenceClient_CodeGDO |
| 15 | ReferenceClient_NomPoste |
| 16 | Contact_ChargeAffaires_Nom |
| 17 | Contact_ChargeAffaires_Tel |
| 18 | Contact_Receptionnaire_Nom |
| 19 | Contact_Receptionnaire_Tel |
| 20 | PAC_ID |
| 21 | PAC_Serial |
| 22 | PAC_Poids |
| 23 | Enveloppe_Serial |
| 24 | BL_Commentaire |
| 25 | Lien_PDF_BL_Emis |
| 26 | BL_Reception_Date |
| 27 | BL_Reception_heure |
| 28 | BL_Reception_GPS |
| 29 | BL_Reception_Valdidee |
| 30 | BL_Reception_Nom_Signataire |
| 31 | Lien_PDF_BL_Validé |
| 32 | CreationDateTime |
| 33 | CreationUser |
| 34 | CreationDevice |
| 35 | EditCount |
| 36 | EditDateTime |
| 37 | EditUser |
| 38 | EditDevice |
| 39 | Update |
| 40 | Automation_Trigger |
| 41 | Automation_Tracking |
| 42 | Form_Type |
| 43 | Temp1 |
| 44 | BL_Numero_Formatted |
| 45 | Current_User_Role_V |
| 46 | RAZ lien |
| 47 | ExécuterScriptGénérationPDFBL |
| 48 | RecupNomFichier |
| 49 | RAZ Trigger |

### Table: RAZ lien Output

**Nombre de colonnes:** 45

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | ID_BL |
| 3 | BL_Numero |
| 4 | BL_360sc |
| 5 | Statut_BL |
| 6 | BL_Date |
| 7 | CommandeClient_Numero |
| 8 | Client_Nom |
| 9 | Client_Adresse |
| 10 | Livraison_Nom_Site |
| 11 | Livraison_Adresse |
| 12 | RefClient_Affaire |
| 13 | ReferenceClient_CMR |
| 14 | ReferenceClient_CodeGDO |
| 15 | ReferenceClient_NomPoste |
| 16 | Contact_ChargeAffaires_Nom |
| 17 | Contact_ChargeAffaires_Tel |
| 18 | Contact_Receptionnaire_Nom |
| 19 | Contact_Receptionnaire_Tel |
| 20 | PAC_ID |
| 21 | PAC_Serial |
| 22 | PAC_Poids |
| 23 | Enveloppe_Serial |
| 24 | BL_Commentaire |
| 25 | Lien_PDF_BL_Emis |
| 26 | BL_Reception_Date |
| 27 | BL_Reception_heure |
| 28 | BL_Reception_GPS |
| 29 | BL_Reception_Valdidee |
| 30 | BL_Reception_Nom_Signataire |
| 31 | Lien_PDF_BL_Validé |
| 32 | CreationDateTime |
| 33 | CreationUser |
| 34 | CreationDevice |
| 35 | EditCount |
| 36 | EditDateTime |
| 37 | EditUser |
| 38 | EditDevice |
| 39 | Update |
| 40 | Automation_Trigger |
| 41 | Automation_Tracking |
| 42 | Form_Type |
| 43 | Temp1 |
| 44 | BL_Numero_Formatted |
| 45 | Current_User_Role_V |

### Table: ExécuterScriptGénérationPDFBL Output

**Nombre de colonnes:** 2

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | Output |

### Table: RecupNomFichier Output

**Nombre de colonnes:** 45

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | ID_BL |
| 3 | BL_Numero |
| 4 | BL_360sc |
| 5 | Statut_BL |
| 6 | BL_Date |
| 7 | CommandeClient_Numero |
| 8 | Client_Nom |
| 9 | Client_Adresse |
| 10 | Livraison_Nom_Site |
| 11 | Livraison_Adresse |
| 12 | RefClient_Affaire |
| 13 | ReferenceClient_CMR |
| 14 | ReferenceClient_CodeGDO |
| 15 | ReferenceClient_NomPoste |
| 16 | Contact_ChargeAffaires_Nom |
| 17 | Contact_ChargeAffaires_Tel |
| 18 | Contact_Receptionnaire_Nom |
| 19 | Contact_Receptionnaire_Tel |
| 20 | PAC_ID |
| 21 | PAC_Serial |
| 22 | PAC_Poids |
| 23 | Enveloppe_Serial |
| 24 | BL_Commentaire |
| 25 | Lien_PDF_BL_Emis |
| 26 | BL_Reception_Date |
| 27 | BL_Reception_heure |
| 28 | BL_Reception_GPS |
| 29 | BL_Reception_Valdidee |
| 30 | BL_Reception_Nom_Signataire |
| 31 | Lien_PDF_BL_Validé |
| 32 | CreationDateTime |
| 33 | CreationUser |
| 34 | CreationDevice |
| 35 | EditCount |
| 36 | EditDateTime |
| 37 | EditUser |
| 38 | EditDevice |
| 39 | Update |
| 40 | Automation_Trigger |
| 41 | Automation_Tracking |
| 42 | Form_Type |
| 43 | Temp1 |
| 44 | BL_Numero_Formatted |
| 45 | Current_User_Role_V |

### Table: RAZ Trigger Output

**Nombre de colonnes:** 45

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | ID_BL |
| 3 | BL_Numero |
| 4 | BL_360sc |
| 5 | Statut_BL |
| 6 | BL_Date |
| 7 | CommandeClient_Numero |
| 8 | Client_Nom |
| 9 | Client_Adresse |
| 10 | Livraison_Nom_Site |
| 11 | Livraison_Adresse |
| 12 | RefClient_Affaire |
| 13 | ReferenceClient_CMR |
| 14 | ReferenceClient_CodeGDO |
| 15 | ReferenceClient_NomPoste |
| 16 | Contact_ChargeAffaires_Nom |
| 17 | Contact_ChargeAffaires_Tel |
| 18 | Contact_Receptionnaire_Nom |
| 19 | Contact_Receptionnaire_Tel |
| 20 | PAC_ID |
| 21 | PAC_Serial |
| 22 | PAC_Poids |
| 23 | Enveloppe_Serial |
| 24 | BL_Commentaire |
| 25 | Lien_PDF_BL_Emis |
| 26 | BL_Reception_Date |
| 27 | BL_Reception_heure |
| 28 | BL_Reception_GPS |
| 29 | BL_Reception_Valdidee |
| 30 | BL_Reception_Nom_Signataire |
| 31 | Lien_PDF_BL_Validé |
| 32 | CreationDateTime |
| 33 | CreationUser |
| 34 | CreationDevice |
| 35 | EditCount |
| 36 | EditDateTime |
| 37 | EditUser |
| 38 | EditDevice |
| 39 | Update |
| 40 | Automation_Trigger |
| 41 | Automation_Tracking |
| 42 | Form_Type |
| 43 | Temp1 |
| 44 | BL_Numero_Formatted |
| 45 | Current_User_Role_V |

### Table: Process for GenerationOFPAC GAS Process Table

**Nombre de colonnes:** 111

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |
| 109 | Creation de l'OF |
| 110 | GAS-PDF-for-AppSheet |
| 111 | ChangerDeStatutPourEnProd |

### Table: Creation de l'OF Output 2

**Nombre de colonnes:** 108

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |

### Table: GAS-PDF-for-AppSheet Output

**Nombre de colonnes:** 1

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |

### Table: ChangerDeStatutPourEnProd Output 2

**Nombre de colonnes:** 108

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |

### Table: Process for FichePostePhotoDatamatrixEnveloppe Process Table

**Nombre de colonnes:** 93

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | FPOSTE-ID |
| 3 | GEN-FAB |
| 4 | DescriptinPoste-DP |
| 5 | PAC_Code_Barre_GS1 |
| 6 | DP-REF |
| 7 | DP-GDO |
| 8 | DP-NOM |
| 9 | DP-MODEL |
| 10 | DP-GSTATUT |
| 11 | DP-SSTATUT |
| 12 | Enveloppe |
| 13 | ENV-PhotoDataMatrix |
| 14 | ENV-DataMatrix |
| 15 | ENV-SERIAL |
| 16 | ENV-SSTATUT |
| 17 | LiaisonHTAetBT |
| 18 | LHB-LHTA |
| 19 | LHB-LBT |
| 20 | LHB-LBTA |
| 21 | LHB-SSTATUT |
| 22 | TabHTA |
| 23 | THTA-GIAI |
| 24 | THTA-Y_BUILD |
| 25 | THTA-D_INSTALL |
| 26 | THTA-FAB |
| 27 | THTA-MODEL |
| 28 | THTA-MODEL-A |
| 29 | THTA-GTINO1 |
| 30 | THTA-SERIAL |
| 31 | THTA-SSTATUT |
| 32 | IndicateurDeDefaut-ILD |
| 33 | ILD-GIAI |
| 34 | ILD-Y_BUILD |
| 35 | ILD-D_INSTALL |
| 36 | ILD-FAB |
| 37 | ILD-MOD |
| 38 | ILD-TYPE |
| 39 | ILD-TYPE-A |
| 40 | ILD-SSTATUT |
| 41 | Transfo |
| 42 | TFO-GIAI |
| 43 | TFO-POWER |
| 44 | TFO-POWER-A |
| 45 | TFO-FAB |
| 46 | TFO-SERIAL |
| 47 | TFO-GTIN |
| 48 | TFO-Y_BUILD |
| 49 | TFO-PV |
| 50 | TFO-PVV |
| 51 | TFO-PC |
| 52 | TFO-PCV |
| 53 | TFO-SSTATUT |
| 54 | TableauBT |
| 55 | TBT-GIAI |
| 56 | TBT-GTIN01 |
| 57 | TBT-Serial21 |
| 58 | TBT-Y_BUILD |
| 59 | TBT-D_INSTALL |
| 60 | TBT-FAB |
| 61 | TBT-FAB-A |
| 62 | TBT-TYPE |
| 63 | TBT-NB_DEP |
| 64 | TBT-NB_DEP_INST |
| 65 | TBT-ENT_FUS |
| 66 | TBT-SSTATUT |
| 67 | FichierFichePoste |
| 68 | headers |
| 69 | params |
| 70 | query |
| 71 | body |
| 72 | webhookUrl |
| 73 | executionMode |
| 74 | CreationDateTime |
| 75 | CreationUser |
| 76 | CreationDevice |
| 77 | EditCount |
| 78 | EditDateTime |
| 79 | EditUser |
| 80 | EditDevice |
| 81 | Update |
| 82 | Automation_Trigger |
| 83 | Automation_Tracking |
| 84 | Form_Type |
| 85 | Temp1 |
| 86 | DP-GTIN_V |
| 87 | DP-sGTIN_V |
| 88 | Related_PAC_V |
| 89 | ENV_AI_Pairs |
| 90 | Current_User_Role_V |
| 91 | New step |
| 92 | CallDecodeGS1 |
| 93 | New step 2 |

### Table: New step Output

**Nombre de colonnes:** 90

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | FPOSTE-ID |
| 3 | GEN-FAB |
| 4 | DescriptinPoste-DP |
| 5 | PAC_Code_Barre_GS1 |
| 6 | DP-REF |
| 7 | DP-GDO |
| 8 | DP-NOM |
| 9 | DP-MODEL |
| 10 | DP-GSTATUT |
| 11 | DP-SSTATUT |
| 12 | Enveloppe |
| 13 | ENV-PhotoDataMatrix |
| 14 | ENV-DataMatrix |
| 15 | ENV-SERIAL |
| 16 | ENV-SSTATUT |
| 17 | LiaisonHTAetBT |
| 18 | LHB-LHTA |
| 19 | LHB-LBT |
| 20 | LHB-LBTA |
| 21 | LHB-SSTATUT |
| 22 | TabHTA |
| 23 | THTA-GIAI |
| 24 | THTA-Y_BUILD |
| 25 | THTA-D_INSTALL |
| 26 | THTA-FAB |
| 27 | THTA-MODEL |
| 28 | THTA-MODEL-A |
| 29 | THTA-GTINO1 |
| 30 | THTA-SERIAL |
| 31 | THTA-SSTATUT |
| 32 | IndicateurDeDefaut-ILD |
| 33 | ILD-GIAI |
| 34 | ILD-Y_BUILD |
| 35 | ILD-D_INSTALL |
| 36 | ILD-FAB |
| 37 | ILD-MOD |
| 38 | ILD-TYPE |
| 39 | ILD-TYPE-A |
| 40 | ILD-SSTATUT |
| 41 | Transfo |
| 42 | TFO-GIAI |
| 43 | TFO-POWER |
| 44 | TFO-POWER-A |
| 45 | TFO-FAB |
| 46 | TFO-SERIAL |
| 47 | TFO-GTIN |
| 48 | TFO-Y_BUILD |
| 49 | TFO-PV |
| 50 | TFO-PVV |
| 51 | TFO-PC |
| 52 | TFO-PCV |
| 53 | TFO-SSTATUT |
| 54 | TableauBT |
| 55 | TBT-GIAI |
| 56 | TBT-GTIN01 |
| 57 | TBT-Serial21 |
| 58 | TBT-Y_BUILD |
| 59 | TBT-D_INSTALL |
| 60 | TBT-FAB |
| 61 | TBT-FAB-A |
| 62 | TBT-TYPE |
| 63 | TBT-NB_DEP |
| 64 | TBT-NB_DEP_INST |
| 65 | TBT-ENT_FUS |
| 66 | TBT-SSTATUT |
| 67 | FichierFichePoste |
| 68 | headers |
| 69 | params |
| 70 | query |
| 71 | body |
| 72 | webhookUrl |
| 73 | executionMode |
| 74 | CreationDateTime |
| 75 | CreationUser |
| 76 | CreationDevice |
| 77 | EditCount |
| 78 | EditDateTime |
| 79 | EditUser |
| 80 | EditDevice |
| 81 | Update |
| 82 | Automation_Trigger |
| 83 | Automation_Tracking |
| 84 | Form_Type |
| 85 | Temp1 |
| 86 | DP-GTIN_V |
| 87 | DP-sGTIN_V |
| 88 | Related_PAC_V |
| 89 | ENV_AI_Pairs |
| 90 | Current_User_Role_V |

### Table: CallDecodeGS1 Output

**Nombre de colonnes:** 2

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | Output |

### Table: New step 2 Output

**Nombre de colonnes:** 90

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | FPOSTE-ID |
| 3 | GEN-FAB |
| 4 | DescriptinPoste-DP |
| 5 | PAC_Code_Barre_GS1 |
| 6 | DP-REF |
| 7 | DP-GDO |
| 8 | DP-NOM |
| 9 | DP-MODEL |
| 10 | DP-GSTATUT |
| 11 | DP-SSTATUT |
| 12 | Enveloppe |
| 13 | ENV-PhotoDataMatrix |
| 14 | ENV-DataMatrix |
| 15 | ENV-SERIAL |
| 16 | ENV-SSTATUT |
| 17 | LiaisonHTAetBT |
| 18 | LHB-LHTA |
| 19 | LHB-LBT |
| 20 | LHB-LBTA |
| 21 | LHB-SSTATUT |
| 22 | TabHTA |
| 23 | THTA-GIAI |
| 24 | THTA-Y_BUILD |
| 25 | THTA-D_INSTALL |
| 26 | THTA-FAB |
| 27 | THTA-MODEL |
| 28 | THTA-MODEL-A |
| 29 | THTA-GTINO1 |
| 30 | THTA-SERIAL |
| 31 | THTA-SSTATUT |
| 32 | IndicateurDeDefaut-ILD |
| 33 | ILD-GIAI |
| 34 | ILD-Y_BUILD |
| 35 | ILD-D_INSTALL |
| 36 | ILD-FAB |
| 37 | ILD-MOD |
| 38 | ILD-TYPE |
| 39 | ILD-TYPE-A |
| 40 | ILD-SSTATUT |
| 41 | Transfo |
| 42 | TFO-GIAI |
| 43 | TFO-POWER |
| 44 | TFO-POWER-A |
| 45 | TFO-FAB |
| 46 | TFO-SERIAL |
| 47 | TFO-GTIN |
| 48 | TFO-Y_BUILD |
| 49 | TFO-PV |
| 50 | TFO-PVV |
| 51 | TFO-PC |
| 52 | TFO-PCV |
| 53 | TFO-SSTATUT |
| 54 | TableauBT |
| 55 | TBT-GIAI |
| 56 | TBT-GTIN01 |
| 57 | TBT-Serial21 |
| 58 | TBT-Y_BUILD |
| 59 | TBT-D_INSTALL |
| 60 | TBT-FAB |
| 61 | TBT-FAB-A |
| 62 | TBT-TYPE |
| 63 | TBT-NB_DEP |
| 64 | TBT-NB_DEP_INST |
| 65 | TBT-ENT_FUS |
| 66 | TBT-SSTATUT |
| 67 | FichierFichePoste |
| 68 | headers |
| 69 | params |
| 70 | query |
| 71 | body |
| 72 | webhookUrl |
| 73 | executionMode |
| 74 | CreationDateTime |
| 75 | CreationUser |
| 76 | CreationDevice |
| 77 | EditCount |
| 78 | EditDateTime |
| 79 | EditUser |
| 80 | EditDevice |
| 81 | Update |
| 82 | Automation_Trigger |
| 83 | Automation_Tracking |
| 84 | Form_Type |
| 85 | Temp1 |
| 86 | DP-GTIN_V |
| 87 | DP-sGTIN_V |
| 88 | Related_PAC_V |
| 89 | ENV_AI_Pairs |
| 90 | Current_User_Role_V |

### Table: Process for  ProcessEnvoiARDetail Process Table

**Nombre de colonnes:** 73

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |
| 69 | Track 4.5 |
| 70 | trackAR |
| 71 | trackmail |
| 72 | RAZ Automation |
| 73 | Chgnt de statut commande : MAIL_AR_OK |

### Table: Track 4.5 Output

**Nombre de colonnes:** 68

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |

### Table: trackAR Output

**Nombre de colonnes:** 68

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |

### Table: trackmail Output

**Nombre de colonnes:** 68

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |

### Table: RAZ Automation Output

**Nombre de colonnes:** 68

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |

### Table: Chgnt de statut commande : MAIL AR OK Output

**Nombre de colonnes:** 68

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |

### Table: Process for GenerationOFPAC-Multiple Process Table

**Nombre de colonnes:** 114

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |
| 109 | Creation de l'OF |
| 110 | creerOFPrincipalEtElec360sc |
| 111 | Recup resultat |
| 112 | en fonction du resultat |
| 113 | recup les urls et les AvatarID des OF |
| 114 | ChangerDeStatutPourEnProd |

### Table: Creation de l'OF Output 3

**Nombre de colonnes:** 108

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |

### Table: creerOFPrincipalEtElec360sc Output

**Nombre de colonnes:** 2

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | Output |

### Table: Recup resultat Output

**Nombre de colonnes:** 108

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |

### Table: en fonction du resultat Output

**Nombre de colonnes:** 2

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | Result |

### Table: recup les urls et les AvatarID des OF Output

**Nombre de colonnes:** 108

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |

### Table: ChangerDeStatutPourEnProd Output 3

**Nombre de colonnes:** 108

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |

### Table: Process for Creation de Ressources Process Table

**Nombre de colonnes:** 24

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | Ressource-ID |
| 3 | Ressource_Type |
| 4 | Resource_Nom |
| 5 | Commentaire |
| 6 | Actif |
| 7 | ID360sc |
| 8 | Dernière_Connexion |
| 9 | CreationDateTime |
| 10 | CreationUser |
| 11 | CreationDevice |
| 12 | EditCount |
| 13 | EditDateTime |
| 14 | EditUser |
| 15 | EditDevice |
| 16 | Update |
| 17 | Automation_Trigger |
| 18 | Automation_Tracking |
| 19 | Form_Type |
| 20 | Temp1 |
| 21 | QR-Code_Ressource_V |
| 22 | AffichePDF_V |
| 23 | creer la ressource |
| 24 | recup resultat |

### Table: creer la ressource Output

**Nombre de colonnes:** 2

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | Output |

### Table: recup resultat Output 2

**Nombre de colonnes:** 22

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | Ressource-ID |
| 3 | Ressource_Type |
| 4 | Resource_Nom |
| 5 | Commentaire |
| 6 | Actif |
| 7 | ID360sc |
| 8 | Dernière_Connexion |
| 9 | CreationDateTime |
| 10 | CreationUser |
| 11 | CreationDevice |
| 12 | EditCount |
| 13 | EditDateTime |
| 14 | EditUser |
| 15 | EditDevice |
| 16 | Update |
| 17 | Automation_Trigger |
| 18 | Automation_Tracking |
| 19 | Form_Type |
| 20 | Temp1 |
| 21 | QR-Code_Ressource_V |
| 22 | AffichePDF_V |

### Table: Process for User Activation Trigger - 1 Process Table

**Nombre de colonnes:** 29

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | User_Email |
| 3 | User_Role |
| 4 | User_Nom |
| 5 | User_Prénom |
| 6 | Actif |
| 7 | Avatar |
| 8 | UserID360sc |
| 9 | Mc360scConnection |
| 10 | Commentaire |
| 11 | Dernière_Connexion |
| 12 | CreationDateTime |
| 13 | CreationUser |
| 14 | CreationDevice |
| 15 | EditCount |
| 16 | EditDateTime |
| 17 | EditUser |
| 18 | EditDevice |
| 19 | Update |
| 20 | Automation_Trigger |
| 21 | Automation_Tracking |
| 22 | Form_Type |
| 23 | Temp1 |
| 24 | Current_User_Role_V |
| 25 | UserQR-CodeConnection_V |
| 26 | si l'utilisateur 360sc existe déjà |
| 27 | GenerationNouvelIDUser360sc |
| 28 | RecupID |
| 29 | ActiverUtilisateur |

### Table: si l'utilisateur 360sc existe déjà Output

**Nombre de colonnes:** 2

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | Result |

### Table: GenerationNouvelIDUser360sc Output

**Nombre de colonnes:** 2

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | Output |

### Table: RecupID Output

**Nombre de colonnes:** 25

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | User_Email |
| 3 | User_Role |
| 4 | User_Nom |
| 5 | User_Prénom |
| 6 | Actif |
| 7 | Avatar |
| 8 | UserID360sc |
| 9 | Mc360scConnection |
| 10 | Commentaire |
| 11 | Dernière_Connexion |
| 12 | CreationDateTime |
| 13 | CreationUser |
| 14 | CreationDevice |
| 15 | EditCount |
| 16 | EditDateTime |
| 17 | EditUser |
| 18 | EditDevice |
| 19 | Update |
| 20 | Automation_Trigger |
| 21 | Automation_Tracking |
| 22 | Form_Type |
| 23 | Temp1 |
| 24 | Current_User_Role_V |
| 25 | UserQR-CodeConnection_V |

### Table: ActiverUtilisateur Output

**Nombre de colonnes:** 1

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |

### Table: Process for User desactivation Trigger Process Table

**Nombre de colonnes:** 26

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | User_Email |
| 3 | User_Role |
| 4 | User_Nom |
| 5 | User_Prénom |
| 6 | Actif |
| 7 | Avatar |
| 8 | UserID360sc |
| 9 | Mc360scConnection |
| 10 | Commentaire |
| 11 | Dernière_Connexion |
| 12 | CreationDateTime |
| 13 | CreationUser |
| 14 | CreationDevice |
| 15 | EditCount |
| 16 | EditDateTime |
| 17 | EditUser |
| 18 | EditDevice |
| 19 | Update |
| 20 | Automation_Trigger |
| 21 | Automation_Tracking |
| 22 | Form_Type |
| 23 | Temp1 |
| 24 | Current_User_Role_V |
| 25 | UserQR-CodeConnection_V |
| 26 | DesactiveUtilisateur |

### Table: DesactiveUtilisateur Output

**Nombre de colonnes:** 1

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |

### Table: Process for 1 - Création en masse des OF - 1 Process Table

**Nombre de colonnes:** 11

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CommandeOF_ID |
| 3 | _SelectionPiece |
| 4 | PB_Type_REF |
| 5 | _SelectionCouleur |
| 6 | PAC_Couleur_REF |
| 7 | PAC_Couleur_AUTRE |
| 8 | Nombre_A_Creer |
| 9 | DateLimiteProd |
| 10 | Timestamp |
| 11 | Créer les lignes OF via API |

### Table: Créer les lignes OF via API Output

**Nombre de colonnes:** 1

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |

### Table: Process for 1b - Attribution du N OF - 1 Process Table

**Nombre de colonnes:** 30

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | OFC_ID |
| 3 | PB_Type_REF |
| 4 | PB_sGTIN |
| 5 | OFC-STATUT |
| 6 | PAC_Couleur_REF |
| 7 | PAC_Couleur_AUTRE |
| 8 | Date_OF |
| 9 | DateLimiteProd |
| 10 | N_OF |
| 11 | COUNT_OF |
| 12 | FichierPDFOF |
| 13 | CreationDateTime |
| 14 | CreationUser |
| 15 | CreationDevice |
| 16 | EditCount |
| 17 | EditDateTime |
| 18 | EditUser |
| 19 | EditDevice |
| 20 | Update |
| 21 | Automation_Trigger |
| 22 | Automation_Tracking |
| 23 | Form_Type |
| 24 | Temp1 |
| 25 | _libéléPieceBéton_V |
| 26 | _CODETCouleur_V |
| 27 | _libéléCouleur_V |
| 28 | _OF-Couleur-File_V |
| 29 | Définir le N_OF |
| 30 | Non de Fichier |

### Table: Définir le N OF Output

**Nombre de colonnes:** 28

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | OFC_ID |
| 3 | PB_Type_REF |
| 4 | PB_sGTIN |
| 5 | OFC-STATUT |
| 6 | PAC_Couleur_REF |
| 7 | PAC_Couleur_AUTRE |
| 8 | Date_OF |
| 9 | DateLimiteProd |
| 10 | N_OF |
| 11 | COUNT_OF |
| 12 | FichierPDFOF |
| 13 | CreationDateTime |
| 14 | CreationUser |
| 15 | CreationDevice |
| 16 | EditCount |
| 17 | EditDateTime |
| 18 | EditUser |
| 19 | EditDevice |
| 20 | Update |
| 21 | Automation_Trigger |
| 22 | Automation_Tracking |
| 23 | Form_Type |
| 24 | Temp1 |
| 25 | _libéléPieceBéton_V |
| 26 | _CODETCouleur_V |
| 27 | _libéléCouleur_V |
| 28 | _OF-Couleur-File_V |

### Table: Non de Fichier Output

**Nombre de colonnes:** 28

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | OFC_ID |
| 3 | PB_Type_REF |
| 4 | PB_sGTIN |
| 5 | OFC-STATUT |
| 6 | PAC_Couleur_REF |
| 7 | PAC_Couleur_AUTRE |
| 8 | Date_OF |
| 9 | DateLimiteProd |
| 10 | N_OF |
| 11 | COUNT_OF |
| 12 | FichierPDFOF |
| 13 | CreationDateTime |
| 14 | CreationUser |
| 15 | CreationDevice |
| 16 | EditCount |
| 17 | EditDateTime |
| 18 | EditUser |
| 19 | EditDevice |
| 20 | Update |
| 21 | Automation_Trigger |
| 22 | Automation_Tracking |
| 23 | Form_Type |
| 24 | Temp1 |
| 25 | _libéléPieceBéton_V |
| 26 | _CODETCouleur_V |
| 27 | _libéléCouleur_V |
| 28 | _OF-Couleur-File_V |

### Table: Process for EmailChargeAffaire Process Table

**Nombre de colonnes:** 70

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |
| 69 | trackmail |
| 70 | TrackEnvoi |

### Table: trackmail Output 2

**Nombre de colonnes:** 68

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |

### Table: TrackEnvoi Output

**Nombre de colonnes:** 68

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |

### Table: Process for  ProcessCreationPAC Process Table

**Nombre de colonnes:** 71

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |
| 69 | Track 4.5 |
| 70 | création du PAC |
| 71 | Chgnt de statut commande : PAC_CREE |

### Table: Track 4.5 Output 2

**Nombre de colonnes:** 68

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |

### Table: création du PAC Output

**Nombre de colonnes:** 68

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |

### Table: Chgnt de statut commande : PAC CREE Output

**Nombre de colonnes:** 68

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |

### Table: Process for GenerationOFPAC-TIPI&Principal Process Table

**Nombre de colonnes:** 114

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |
| 109 | Creation de l'OF |
| 110 | creerOFPrincipalEtTIPI360sc |
| 111 | Recup resultat |
| 112 | en fonction du resultat |
| 113 | recup les urls et les AvatarID des OF |
| 114 | ChangerDeStatutPourEnProd |

### Table: Creation de l'OF Output 4

**Nombre de colonnes:** 108

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |

### Table: creerOFPrincipalEtTIPI360sc Output

**Nombre de colonnes:** 2

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | Output |

### Table: Recup resultat Output 3

**Nombre de colonnes:** 108

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |

### Table: en fonction du resultat Output 2

**Nombre de colonnes:** 2

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | Result |

### Table: recup les urls et les AvatarID des OF Output 2

**Nombre de colonnes:** 108

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |

### Table: ChangerDeStatutPourEnProd Output 4

**Nombre de colonnes:** 108

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | PAC_ID |
| 3 | PAC_GTIN |
| 4 | PAC_sGTIN |
| 5 | PAC_RETOUR_360scID |
| 6 | PAC_RETOUR_360scID_OK |
| 7 | PAC_360scID |
| 8 | PAC_360scAvatarID |
| 9 | PAC_360scID_Historique |
| 10 | PAC_360scID_ENV |
| 11 | PAC_360scID_ENV_Historique |
| 12 | PAC_360scID_DALLE |
| 13 | PAC_360scID_DALLE_Historique |
| 14 | PAC_360scID_TOIT |
| 15 | PAC_360scID_TOIT_Historique |
| 16 | PAC_360scID_ELEC |
| 17 | PAC_360scAvatarID_ELEC |
| 18 | PAC_360scID_ELEC_Historique |
| 19 | PAC_360scID_TIPI |
| 20 | PAC_360scAvatarID_TIPI |
| 21 | PAC_360scID_TIPI_Historique |
| 22 | PAC_Statut |
| 23 | PAC_Nom |
| 24 | PAC_GDO |
| 25 | PAC_CMD_ID |
| 26 | PAC_CMD_REF_Client |
| 27 | PAC_CMD_AFFAIRE |
| 28 | PAC_CMD_CMR |
| 29 | PAC_CMD_Date-Livraison |
| 30 | PAC_Date_Debut_Prod |
| 31 | PAC_date_Bapteme |
| 32 | PAC_Prio |
| 33 | PAC_Commentaire |
| 34 | PAC_Enveloppe_REF |
| 35 | PAC_Couleur_REF |
| 36 | PAC_Pose_Tableau_REF |
| 37 | PAC_Equipement-HTA-Option |
| 38 | PAC_Tableau_Ref |
| 39 | PAC_Transformateur_Ref |
| 40 | PAC_TIPI_Ref |
| 41 | PAC_LADAC_Ref |
| 42 | PAC_LADAC2_Ref |
| 43 | PAC_LADAC_Option_Ref |
| 44 | PAC_Option1_Ref |
| 45 | PAC_Option2_Ref |
| 46 | PAC_Option3_Ref |
| 47 | PAC_Option4_Ref |
| 48 | PAC_Option5_Ref |
| 49 | PAC_Option6_Ref |
| 50 | PAC_Option7_Ref |
| 51 | Date_OF |
| 52 | PAC_N_OF |
| 53 | COUNT_OF |
| 54 | FichierPDFOF |
| 55 | CreationDateTime |
| 56 | CreationUser |
| 57 | CreationDevice |
| 58 | EditCount |
| 59 | EditDateTime |
| 60 | EditUser |
| 61 | EditDevice |
| 62 | GestionErreur |
| 63 | Update |
| 64 | Automation_Trigger |
| 65 | Automation_Tracking |
| 66 | Form_Type |
| 67 | Temp1 |
| 68 | CompteurNumérique |
| 69 | CompteurHexadécimal |
| 70 | Related_CMDREF |
| 71 | Related_CMDCodet |
| 72 | Libelle_Couleur |
| 73 | PAC_TIPI_Libelle_V |
| 74 | Libelle_Enveloppe |
| 75 | Libelle_Equipement-HTA-Option |
| 76 | Separateur Couleur |
| 77 | PAC_Enveloppe_Codet_V |
| 78 | PAC_Couleur_Codet_V |
| 79 | PAC_TableauCodet_V |
| 80 | PAC_TableauLibelle_V |
| 81 | PAC_TransfoCodet_V |
| 82 | PAC_TransfoLibelle_V |
| 83 | PAC_TransfoPuissance_V |
| 84 | PAC_TIPI_Codet_V |
| 85 | PAC_Option1_Libelle_V |
| 86 | PAC_Option2_Libelle_V |
| 87 | PAC_Option3_Libelle_V |
| 88 | PAC_Option4_Libelle_V |
| 89 | PAC_Option5_Libelle_V |
| 90 | PAC_Option6_Libelle_V |
| 91 | PAC_Option7_Libelle_V |
| 92 | PAC_LADAC_Libelle_V |
| 93 | PAC_LADAC_Option_Libelle_V |
| 94 | OF-PDF_V |
| 95 | PAC_N_OF_DISPLAY_V |
| 96 | PAC_Code_Barre_GS1_V |
| 97 | PAC_Code_Barre_Image_URL_V |
| 98 | Related DATA_FICHE_DE_POSTE_DE_PACs |
| 99 | Current_User_Role_V |
| 100 | PAC_360scID-QR_V |
| 101 | PAC_360scID_ENV-QR_V |
| 102 | PAC_360scID_DALLE-QR_V |
| 103 | PAC_360scID_TOIT-QR_V |
| 104 | PAC_360scID_ELEC-QR_V |
| 105 | PAC_CodetPourOFELEC_V |
| 106 | PAC_CodetLADAC_V |
| 107 | PAC_360scID_TIPI_QR_V |
| 108 | PAC_LADAC2_Libelle_V |

### Table: Process for  ProcessEnvoiARDetailSECOUR Process Table

**Nombre de colonnes:** 72

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |
| 69 | Track 4.5 |
| 70 | trackAR |
| 71 | trackmail |
| 72 | RAZ Automation |

### Table: Track 4.5 Output 3

**Nombre de colonnes:** 68

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |

### Table: trackAR Output 2

**Nombre de colonnes:** 68

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |

### Table: trackmail Output 3

**Nombre de colonnes:** 68

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |

### Table: RAZ Automation Output 2

**Nombre de colonnes:** 68

| # | Nom de la colonne |
|---|---|
| 1 | Instance Id |
| 2 | CMDREF |
| 3 | CMDRefEnedis |
| 4 | CMDFichierCommande |
| 5 | CMDGDO |
| 6 | CMDType |
| 7 | CMDStatut |
| 8 | CMDAR-OnOff |
| 9 | CMDAR |
| 10 | CMDLienAR |
| 11 | CMD_Mail_CAE_Date |
| 12 | CMD_Mail_CAE_Par |
| 13 | CMDCreePar |
| 14 | CMDCreeDate |
| 15 | CMDInterlocuteurServal |
| 16 | CMDEmailCommande |
| 17 | CMDNomAdresseLivraison |
| 18 | CMDAdresseDeLivraison |
| 19 | CMDComplementAdresseDeLivraison |
| 20 | CMDCodePostalAdresseDeLivraison |
| 21 | CMDVilleAdresseDeLivraison |
| 22 | CMDPaysAdresseDeLivraison |
| 23 | CMDGPSAdresseDeLivraison |
| 24 | CMDCommentaireAdresseDeLivraison |
| 25 | CMDPlateformeServal |
| 26 | CMDDateDeRéceptionDemandée |
| 27 | CMDNomDuPAC |
| 28 | CMDChargeAffaireNom |
| 29 | CMDChargeAffaireTel |
| 30 | CMDChargeAffaireEmail |
| 31 | CMDRéceptionaireNom |
| 32 | CMDRéceptionaireTel |
| 33 | CMDRéceptionaireEmail |
| 34 | CMDTotalHT |
| 35 | CMDFSignature |
| 36 | CMDDateCommande |
| 37 | CMDNumCMR |
| 38 | CMDNuméroAffaire |
| 39 | CMDTableauCodet |
| 40 | CMDTableauCodetNom |
| 41 | CMDTransfoCodet |
| 42 | CMDTransfoCodetNom |
| 43 | CMDTransfoCodetPuissance |
| 44 | CMD2LADAC |
| 45 | CMD_BienConfie_Statut |
| 46 | CMDAutreCommentaire |
| 47 | CreationDateTime |
| 48 | CreationUser |
| 49 | CreationDevice |
| 50 | EditCount |
| 51 | EditDateTime |
| 52 | EditUser |
| 53 | EditDevice |
| 54 | Update |
| 55 | Automation_Trigger |
| 56 | Automation_Tracking |
| 57 | Form_Type |
| 58 | Temp1 |
| 59 | Related CommandeENEDISCodets |
| 60 | VC_Adresse_Pour_Affichage |
| 61 | CMDSemaineLivraisonDemandée_V |
| 62 | CMDTIPICodet |
| 63 | CMDTIPIdesignation |
| 64 | CMDCodet_COULEUR |
| 65 | CMDCodetNom_COULEUR |
| 66 | Current_User_Role_V |
| 67 | Total_Commande_Price_V |
| 68 | TotalCaluléOK_V |

