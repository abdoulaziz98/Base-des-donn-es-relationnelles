Soit à concevoir une base de données relationnelle pour une industrie de production quelconque 
qui transforme un ensemble de matières premières en produits finis. Les informations considérées 
sont l’achat et le stockage des matières premières, la production, le stockage et la vente des produits 
finis sachant que : - - -  
A chaque achat est associé plusieurs matières premières ; 
Chaque production utilise plusieurs matières premières et permet de fabriquer un seul type 
de produit en plusieurs exemplaires ; 
Chaque vente concerne plusieurs types de produits finis en plusieurs exemplaires. 
Les principales tâches à réaliser sont les suivantes : 
1) Proposer un modèle entité-association modélisant conceptuellement ce système en 
fonction du type d’industrie à spécifier ; 
2) Transformer le modèle obtenu en modèle relationnel puis implémenter la base de données 
correspondante en utilisant MySQL Workbench ; 
3) Donner le code SQL de opérations suivantes : 
a. Sélectionner tous la « désignation » et le « prix » de toutes les matières premières ; 
b. Sélectionner la « référence » (ou l’identifiant) de production, la « désignation », le 
« coût_unitaire_de_production », le « prix_unitaire_de_vente » et la « quantité » 
produite relativement à tous les produits fabriqués ; 
c. Sélectionner toutes les informations sur les produits finis fabriqués à base d’une 
matière première dont la référence (ou l’identifiant) est 15. 
4) Créer une procédure embarquée permettant de retrouver permettant de lister la désignation 
et la quantité des produits finis en stock ainsi que les triggers appelant cette procédure à 
chaque ajout, mise à jour ou suppression d’un produit fini. 
5) Proposer une application simple en Python avec ou sans interface graphique permettant 
d’effectuer les opérations CRUD (Create-Read-Update-Delete, c’est-à-dire insertion, 
modification, listage et suppression des tuples) sur les différentes tables de cette base de 
données.   
