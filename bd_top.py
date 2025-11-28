import streamlit as st
import mysql.connector
import pandas as pd

# Classe pour la gestion de la base de données
class Database:
    def __init__(self):
        self.connection = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="root",
            database="mon_entreprise"
        )
        self.cursor = self.connection.cursor()

    def create(self, query, data):
        self.cursor.execute(query, data)
        self.connection.commit()

    def read(self, query):
        self.cursor.execute(query)
        return self.cursor.fetchall()

    def update(self, query, data):
        self.cursor.execute(query, data)
        self.connection.commit()

    def delete(self, query, data):
        self.cursor.execute(query, data)
        self.connection.commit()


# Initialisation de la base de données
db = Database()

# Application principale
st.title("Application Gestion de Mon Entreprise")

# Choix de la section
section = st.sidebar.selectbox(
    "Choisissez une section",
    [
        "Matière Première",
        "Achat",
        "Achat Matière Première",
        "Produit Fini",
        "Production Produit Fini",
        "Vente",
        "Vente Produit Fini"
    ]
)

# --- Options de modification (Ajouter, Modifier, Supprimer) ---
action = st.sidebar.radio("Choisissez l'action", ["Ajouter", "Modifier", "Supprimer"])

# --- Section Matière Première ---
if section == "Matière Première":
    st.header("Matière Première")

    # Afficher les données
    data = db.read("SELECT * FROM Matiere_Premiere")
    df = pd.DataFrame(data, columns=["ID", "Désignation", "Prix", "Stock_MP"])
    st.dataframe(df)

    if action == "Ajouter":
        # Ajouter une matière première
        with st.form("matiere_premiere_form"):
            designation = st.text_input("Désignation")
            prix = st.number_input("Prix", min_value=0.0, step=0.1)
            stock_mp = st.number_input("Stock_MP", min_value=0.0, step=0.1)
            submitted = st.form_submit_button("Ajouter")
            if submitted:
                db.create("INSERT INTO Matiere_Premiere (Designation, Prix, Stock_MP) VALUES (%s, %s, %s)", (designation, prix, stock_mp))
                st.success("Matière Première ajoutée !")

    elif action == "Modifier":
        # Modifier une matière première
        with st.form("modifier_matiere_premiere_form"):
            matiere_id = st.number_input("ID de la Matière Première à modifier", min_value=0, step=1)
            designation = st.text_input("Nouvelle Désignation")
            prix = st.number_input("Nouveau Prix", min_value=0.0, step=0.1)
            stock_mp = st.number_input("Nouveau stock", min_value=0.0, step=0.1)
            submitted = st.form_submit_button("Mettre à jour")
            if submitted:
                db.update("UPDATE Matiere_Premiere SET Designation = %s, Prix = %s, Stock_MP = %s WHERE ID_MP = %s", 
                          (designation, prix, stock_mp, matiere_id))
                st.success("Matière Première modifiée !")

    elif action == "Supprimer":
        # Supprimer une matière première
        delete_id = st.number_input("ID à supprimer", min_value=0, step=1)
        if st.button("Supprimer"):
            db.delete("DELETE FROM Matiere_Premiere WHERE ID_MP = %s", (delete_id,))
            st.success("Matière Première supprimée !")

# --- Section Achat ---
elif section == "Achat":
    st.header("Achat")

    # Afficher les données
    data = db.read("SELECT * FROM Achat")
    df = pd.DataFrame(data, columns=["ID", "Date", "Fournisseur"])
    st.dataframe(df)

    if action == "Ajouter":
        # Ajouter un achat
        with st.form("achat_form"):
            date = st.date_input("Date")
            fournisseur = st.text_input("Fournisseur")
            submitted = st.form_submit_button("Ajouter")
            if submitted:
                db.create("INSERT INTO Achat (Date, Fournisseur) VALUES (%s, %s)", (date, fournisseur))
                st.success("Achat ajouté !")

    elif action == "Modifier":
        # Modifier un achat
        with st.form("modifier_achat_form"):
            achat_id = st.number_input("ID de l'Achat à modifier", min_value=0, step=1)
            date = st.date_input("Nouvelle Date")
            fournisseur = st.text_input("Nouveau Fournisseur")
            submitted = st.form_submit_button("Mettre à jour")
            if submitted:
                db.update("UPDATE Achat SET Date = %s, Fournisseur = %s WHERE ID_Achat = %s", 
                          (date, fournisseur, achat_id))
                st.success("Achat modifié !")

    elif action == "Supprimer":
        # Supprimer un achat
        delete_id = st.number_input("ID Achat à supprimer", min_value=0, step=1)
        if st.button("Supprimer"):
            db.delete("DELETE FROM Achat WHERE ID_Achat = %s", (delete_id,))
            st.success("Achat supprimé !")

# --- Section Achat Matière Première ---
elif section == "Achat Matière Première":
    st.header("Achat Matière Première")

    # Afficher les données
    data = db.read("SELECT * FROM Achat_Matiere_Premiere")
    df = pd.DataFrame(data, columns=["ID Achat", "ID Matière Première", "Quantité"])
    st.dataframe(df)

    if action == "Ajouter":
        # Ajouter un achat matière première
        with st.form("achat_mp_form"):
            id_achat = st.number_input("ID Achat", min_value=0, step=1)
            id_mp = st.number_input("ID Matière Première", min_value=0, step=1)
            quantite = st.number_input("Quantité", min_value=0, step=1)
            submitted = st.form_submit_button("Ajouter")
            if submitted:
                db.create("INSERT INTO Achat_Matiere_Premiere (ID_Achat, ID_MP, Quantite) VALUES (%s, %s, %s)", 
                          (id_achat, id_mp, quantite))
                st.success("Achat Matière Première ajouté !")

    elif action == "Modifier":
        # Modifier un achat matière première
        with st.form("modifier_achat_mp_form"):
            achat_id = st.number_input("ID Achat à modifier", min_value=0, step=1)
            id_mp = st.number_input("ID Matière Première")
            quantite = st.number_input("Nouvelle Quantité")
            submitted = st.form_submit_button("Mettre à jour")
            if submitted:
                db.update("UPDATE Achat_Matiere_Premiere SET ID_MP = %s, Quantite = %s WHERE ID_Achat = %s", 
                          (id_mp, quantite, achat_id))
                st.success("Achat Matière Première modifié !")

    elif action == "Supprimer":
        # Supprimer un achat matière première
        delete_id_achat = st.number_input("ID Achat à supprimer", min_value=0, step=1)
        delete_id_mp = st.number_input("ID Matière Première à supprimer", min_value=0, step=1)
        if st.button("Supprimer"):
            db.delete("DELETE FROM Achat_Matiere_Premiere WHERE ID_Achat = %s AND ID_MP = %s", 
                      (delete_id_achat, delete_id_mp))
            st.success("Achat Matière Première supprimé !")

# --- Section Produit Fini ---
elif section == "Produit Fini":
    st.header("Produit Fini")

    # Afficher les données
    data = db.read("SELECT * FROM Produit_Fini")
    df = pd.DataFrame(data, columns=["ID", "Désignation", "Prix", "Stock_PF"])
    st.dataframe(df)

    if action == "Ajouter":
        # Ajouter un produit fini
        with st.form("produit_fini_form"):
            designation = st.text_input("Désignation")
            prix = st.number_input("Prix", min_value=0.0, step=0.1)
            stock_pf = st.number_input("Stock_PF", min_value=0.0, step=0.1)
            submitted = st.form_submit_button("Ajouter")
            if submitted:
                db.create("INSERT INTO Produit_Fini (Designation, Prix, Stock_PF) VALUES (%s, %s, %s)", (designation, prix, stock_pf))
                st.success("Produit Fini ajouté !")

    elif action == "Modifier":
        # Modifier un produit fini
        with st.form("modifier_produit_fini_form"):
            produit_id = st.number_input("ID du Produit Fini à modifier", min_value=0, step=1)
            designation = st.text_input("Nouvelle Désignation")
            prix = st.number_input("Nouveau Prix", min_value=0.0, step=0.1)
            stock_pf = st.number_input("Nouveau stock", min_value=0.0, step=0.1)

            submitted = st.form_submit_button("Mettre à jour")
            if submitted:
                db.update("UPDATE Produit_Fini SET Designation = %s, Prix = %s, Stock_PF = %s WHERE ID_PF = %s", 
                          (designation, prix, stock_pf, produit_id))
                st.success("Produit Fini modifié !")

    elif action == "Supprimer":
        # Supprimer un produit fini
        delete_id = st.number_input("ID à supprimer", min_value=0, step=1)
        if st.button("Supprimer"):
            db.delete("DELETE FROM Produit_Fini WHERE ID_PF = %s", (delete_id,))
            st.success("Produit Fini supprimé !")

# --- Section Production Produit Fini ---
elif section == "Production Produit Fini":
    st.header("Production Produit Fini")

    # Afficher les données
    data = db.read("SELECT * FROM Production_Produit_Fini")
    df = pd.DataFrame(data, columns=["ID", "ID Produit Fini", "Quantité"])
    st.dataframe(df)

    if action == "Ajouter":
        # Ajouter une production de produit fini
        with st.form("production_produit_fini_form"):
            id_produit_fini = st.number_input("ID Produit Fini", min_value=0, step=1)
            quantite = st.number_input("Quantité", min_value=0, step=1)
            submitted = st.form_submit_button("Ajouter")
            if submitted:
                db.create("INSERT INTO Production_Produit_Fini (ID_Produit_Fini, Quantite) VALUES (%s, %s)", 
                          (id_produit_fini, quantite))
                st.success("Production Produit Fini ajoutée !")

    elif action == "Modifier":
        # Modifier une production de produit fini
        with st.form("modifier_production_produit_fini_form"):
            production_id = st.number_input("ID de la Production à modifier", min_value=0, step=1)
            id_produit_fini = st.number_input("ID Produit Fini")
            quantite = st.number_input("Nouvelle Quantité")
            submitted = st.form_submit_button("Mettre à jour")
            if submitted:
                db.update("UPDATE Production_Produit_Fini SET ID_Produit_Fini = %s, Quantite = %s WHERE ID_Production = %s", 
                          (id_produit_fini, quantite, production_id))
                st.success("Production Produit Fini modifiée !")

    elif action == "Supprimer":
        # Supprimer une production de produit fini
        delete_id = st.number_input("ID Production à supprimer", min_value=0, step=1)
        if st.button("Supprimer"):
            db.delete("DELETE FROM Production_Produit_Fini WHERE ID_Production = %s", (delete_id,))
            st.success("Production Produit Fini supprimée !")

# --- Section Vente ---
elif section == "Vente":
    st.header("Vente")

    # Afficher les données
    data = db.read("SELECT * FROM Vente")
    df = pd.DataFrame(data, columns=["ID", "Date", "Client", "Montant"])
    st.dataframe(df)

    if action == "Ajouter":
        # Ajouter une vente
        with st.form("vente_form"):
            date = st.date_input("Date")
            client = st.text_input("Client")
            montant = st.number_input("Montant", min_value=0.0, step=0.1)
            submitted = st.form_submit_button("Ajouter")
            if submitted:
                db.create("INSERT INTO Vente (Date, Client, Montant) VALUES (%s, %s, %s)", (date, client, montant))
                st.success("Vente ajoutée !")

    elif action == "Modifier":
        # Modifier une vente
        with st.form("modifier_vente_form"):
            vente_id = st.number_input("ID Vente à modifier", min_value=0, step=1)
            date = st.date_input("Nouvelle Date")
            client = st.text_input("Nouveau Client")
            montant = st.number_input("Nouveau Montant", min_value=0.0, step=0.1)
            submitted = st.form_submit_button("Mettre à jour")
            if submitted:
                db.update("UPDATE Vente SET Date = %s, Client = %s, Montant = %s WHERE ID_Vente = %s", 
                          (date, client, montant, vente_id))
                st.success("Vente modifiée !")

    elif action == "Supprimer":
        # Supprimer une vente
        delete_id = st.number_input("ID Vente à supprimer", min_value=0, step=1)
        if st.button("Supprimer"):
            db.delete("DELETE FROM Vente WHERE ID_Vente = %s", (delete_id,))
            st.success("Vente supprimée !")

# --- Section Vente Produit Fini ---
elif section == "Vente Produit Fini":
    st.header("Vente Produit Fini")

    # Afficher les données
    data = db.read("SELECT * FROM Vente_Produit_Fini")
    df = pd.DataFrame(data, columns=["ID Vente", "ID Produit Fini", "Quantité"])
    st.dataframe(df)

    if action == "Ajouter":
        # Ajouter une vente produit fini
        with st.form("vente_produit_fini_form"):
            id_vente = st.number_input("ID Vente", min_value=0, step=1)
            id_produit_fini = st.number_input("ID Produit Fini", min_value=0, step=1)
            quantite = st.number_input("Quantité", min_value=0, step=1)
            submitted = st.form_submit_button("Ajouter")
            if submitted:
                db.create("INSERT INTO Vente_Produit_Fini (ID_Vente, ID_Produit_Fini, Quantite) VALUES (%s, %s, %s)", 
                          (id_vente, id_produit_fini, quantite))
                st.success("Vente Produit Fini ajoutée !")

    elif action == "Modifier":
        # Modifier une vente produit fini
        with st.form("modifier_vente_produit_fini_form"):
            vente_id = st.number_input("ID Vente à modifier", min_value=0, step=1)
            id_produit_fini = st.number_input("ID Produit Fini")
            quantite = st.number_input("Nouvelle Quantité")
            submitted = st.form_submit_button("Mettre à jour")
            if submitted:
                db.update("UPDATE Vente_Produit_Fini SET ID_Produit_Fini = %s, Quantite = %s WHERE ID_Vente = %s", 
                          (id_produit_fini, quantite, vente_id))
                st.success("Vente Produit Fini modifiée !")

    elif action == "Supprimer":
        # Supprimer une vente produit fini
        delete_id_vente = st.number_input("ID Vente à supprimer", min_value=0, step=1)
        delete_id_produit = st.number_input("ID Produit Fini à supprimer", min_value=0, step=1)
        if st.button("Supprimer"):
            db.delete("DELETE FROM Vente_Produit_Fini WHERE ID_Vente = %s AND ID_Produit_Fini = %s", 
                      (delete_id_vente, delete_id_produit))
            st.success("Vente Produit Fini supprimée !")
