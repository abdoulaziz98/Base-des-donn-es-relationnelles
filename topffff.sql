-- Création de la base de données
DROP DATABASE IF EXISTS mon_entreprise;
CREATE DATABASE IF NOT EXISTS mon_entreprise;
USE mon_entreprise;

-- Table des matières premières
CREATE TABLE Matiere_Premiere (
    ID_MP INT AUTO_INCREMENT PRIMARY KEY,
    Designation VARCHAR(255) NOT NULL,
    Prix DECIMAL(10, 2) NOT NULL,
    Stock_MP INT NOT NULL
);

-- Table des achats
CREATE TABLE Achat (
    ID_Achat INT AUTO_INCREMENT PRIMARY KEY,
    Date DATE NOT NULL,
    Fournisseur VARCHAR(255) NOT NULL
);

-- Table de relation achat-matière première (n:n)
CREATE TABLE Achat_Matiere_Premiere (
    ID_Achat INT,
    ID_MP INT,
    Quantite INT NOT NULL,
    PRIMARY KEY (ID_Achat, ID_MP),
    FOREIGN KEY (ID_Achat) REFERENCES Achat(ID_Achat),
    FOREIGN KEY (ID_MP) REFERENCES Matiere_Premiere(ID_MP)
);

-- Table des productions
CREATE TABLE Production (
    ID_Production INT AUTO_INCREMENT PRIMARY KEY,
    Date DATE NOT NULL,
    Cout_Unitaire_Production DECIMAL(10, 2) NOT NULL
);

-- Table de relation production-matière première (n:n)
CREATE TABLE Production_Matiere_Premiere (
    ID_Production INT,
    ID_MP INT,
    Quantite INT NOT NULL,
    PRIMARY KEY (ID_Production, ID_MP),
    FOREIGN KEY (ID_Production) REFERENCES Production(ID_Production),
    FOREIGN KEY (ID_MP) REFERENCES Matiere_Premiere(ID_MP)
);

-- Table des produits finis
CREATE TABLE Produit_Fini (
    ID_PF INT AUTO_INCREMENT PRIMARY KEY,
    Designation VARCHAR(255) NOT NULL,
    Prix_Unitaire_Vente DECIMAL(10, 2) NOT NULL,
    Stock_PF INT NOT NULL
);

-- Table de relation production-produit fini (1:n)
CREATE TABLE Production_Produit_Fini (
    ID_Production INT,
    ID_PF INT,
    Quantite INT NOT NULL,
    PRIMARY KEY (ID_Production, ID_PF),
    FOREIGN KEY (ID_Production) REFERENCES Production(ID_Production),
    FOREIGN KEY (ID_PF) REFERENCES Produit_Fini(ID_PF)
);

-- Table des ventes
CREATE TABLE Vente (
    ID_Vente INT AUTO_INCREMENT PRIMARY KEY,
    Date DATE NOT NULL,
    Client VARCHAR(255) NOT NULL
);

-- Table de relation vente-produit fini (n:n)
CREATE TABLE Vente_Produit_Fini (
    ID_Vente INT,
    ID_PF INT,
    Quantite INT NOT NULL,
    PRIMARY KEY (ID_Vente, ID_PF),
    FOREIGN KEY (ID_Vente) REFERENCES Vente(ID_Vente),
    FOREIGN KEY (ID_PF) REFERENCES Produit_Fini(ID_PF)
);

INSERT INTO Matiere_Premiere (Designation, Prix, Stock_MP) VALUES 
('Acier', 15.50, 1000),
('Plastique', 3.75, 2000),
('Caoutchouc', 2.90, 3000);

INSERT INTO Achat (Date, Fournisseur) VALUES 
('2025-01-10', 'Fournisseur_A'),
('2025-01-11', 'Fournisseur_B'),
('2025-01-12', 'Fournisseur_C');

INSERT INTO Achat_Matiere_Premiere (ID_Achat, ID_MP, Quantite) VALUES 
(1, 1, 100),
(1, 2, 200),
(2, 1, 150),
(2, 3, 300),
(3, 2, 250);

INSERT INTO Production (Date, Cout_Unitaire_Production) VALUES 
('2025-01-13', 5.50),
('2025-01-14', 6.75);

INSERT INTO Production_Matiere_Premiere (ID_Production, ID_MP, Quantite) VALUES 
(1, 1, 50),
(1, 2, 100),
(2, 3, 150);

INSERT INTO Produit_Fini (Designation, Prix_Unitaire_Vente, Stock_PF) VALUES 
('Produit_A', 25.00, 500),
('Produit_B', 35.75, 750);

INSERT INTO Production_Produit_Fini (ID_Production, ID_PF, Quantite) VALUES 
(1, 1, 50),
(2, 2, 75);

INSERT INTO Vente (Date, Client) VALUES 
('2025-01-15', 'Client_X'),
('2025-01-16', 'Client_Y');

INSERT INTO Vente_Produit_Fini (ID_Vente, ID_PF, Quantite) VALUES 
(1, 1, 30),
(2, 2, 50);
#(a) Sélectionner la désignation et le prix de toutes les matières premières
SELECT Designation, Prix 
FROM Matiere_Premiere;

#(b) Sélectionner les informations de production
SELECT p.ID_Production, pf.Designation, p.Cout_Unitaire_Production, pf.Prix_Unitaire_Vente, pp.Quantite
FROM Production p
JOIN Production_Produit_Fini pp ON p.ID_Production = pp.ID_Production
JOIN Produit_Fini pf ON pp.ID_PF = pf.ID_PF;

#(c) Sélectionner les produits fabriqués avec une matière première de Référence 15
SELECT pf.*
FROM Produit_Fini pf
JOIN Production_Produit_Fini pp ON pf.ID_PF = pp.ID_PF
JOIN Production_Matiere_Premiere pm ON pp.ID_Production = pm.ID_Production
WHERE pm.ID_MP <= 15;

#4. Création de la procédure stockée et des triggers
DELIMITER //

CREATE PROCEDURE lister_produits_finis_en_stock()
BEGIN
    SELECT pf.Designation, SUM(vp.Quantite) AS Quantite_En_Stock
    FROM Produit_Fini pf
    LEFT JOIN Vente_Produit_Fini vp ON pf.ID_PF = vp.ID_PF
    GROUP BY pf.Designation;
END //

DELIMITER //

CREATE PROCEDURE lister_produits_finis_en_stock()
BEGIN
    SELECT pf.Designation, SUM(vp.Quantite) AS Quantite_En_Stock
    FROM Produit_Fini pf
    LEFT JOIN Vente_Produit_Fini vp ON pf.ID_PF = vp.ID_PF
    GROUP BY pf.Designation;
END //

DELIMITER //

CREATE PROCEDURE lister_produits_finis_en_stock()
BEGIN
    SELECT pf.Designation, SUM(vp.Quantite) AS Quantite_En_Stock
    FROM Produit_Fini pf
    LEFT JOIN Vente_Produit_Fini vp ON pf.ID_PF = vp.ID_PF
    GROUP BY pf.Designation;
END //

DELIMITER //


