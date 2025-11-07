import streamlit as st
import numpy as np

# Configuration de la page
st.set_page_config(
    page_title="Jeu de Déplacement Diagonal",
    page_icon="🎮",
    layout="wide"
)

# Initialisation de la session state
if 'matrice' not in st.session_state:
    st.session_state.matrice = None
if 'piece_position' not in st.session_state:
    st.session_state.piece_position = None

# Titre principal
st.title("🎮 Jeu de Déplacement Diagonal")
st.markdown("---")

# Sidebar pour les paramètres
with st.sidebar:
    st.header("⚙️ Paramètres")
    
    # Création de la matrice
    st.subheader("Créer la Matrice")
    n = st.number_input("Nombre de lignes (n)", min_value=3, max_value=20, value=5, step=1)
    m = st.number_input("Nombre de colonnes (m)", min_value=3, max_value=20, value=5, step=1)
    
    if st.button("🆕 Créer/Reset Matrice", type="primary"):
        st.session_state.matrice = np.full((n, m), " ")
        st.session_state.piece_position = None
        st.rerun()
    
    st.markdown("---")
    
    # Position initiale de la pièce
    st.subheader("Position de la Pièce")
    if st.session_state.matrice is not None:
        i_pos = st.number_input("Ligne (i)", min_value=0, max_value=n-1, value=3, step=1)
        j_pos = st.number_input("Colonne (j)", min_value=0, max_value=m-1, value=3, step=1)
        
        if st.button("📍 Placer la Pièce"):
            st.session_state.matrice[i_pos][j_pos] = "P"
            st.session_state.piece_position = (i_pos, j_pos)
            st.rerun()

# Fonction pour déplacer la pièce
def deplacer_piece(direction, i_actuel, j_actuel, matrice):
    """
    Déplace la pièce dans une direction diagonale
    """
    i_nouveau = i_actuel
    j_nouveau = j_actuel
    
    # Calcul de la nouvelle position selon la direction
    if direction == "G-H":  # Gauche-Haut
        i_nouveau = i_actuel - 1
        j_nouveau = j_actuel - 1
    elif direction == "G-B":  # Gauche-Bas
        i_nouveau = i_actuel + 1
        j_nouveau = j_actuel - 1
    elif direction == "D-H":  # Droite-Haut
        i_nouveau = i_actuel - 1
        j_nouveau = j_actuel + 1
    elif direction == "D-B":  # Droite-Bas
        i_nouveau = i_actuel + 1
        j_nouveau = j_actuel + 1
    
    # Vérification des limites
    if (i_nouveau >= 0 and i_nouveau < matrice.shape[0] and 
        j_nouveau >= 0 and j_nouveau < matrice.shape[1]):
        
        # Algorithme avec boucles FOR
        for i in range(matrice.shape[0]):
            for j in range(matrice.shape[1]):
                if i == i_actuel and j == j_actuel:
                    matrice[i][j] = " "  # Vider ancienne position
        
        # Placer à la nouvelle position
        matrice[i_nouveau][j_nouveau] = "P"
        st.session_state.piece_position = (i_nouveau, j_nouveau)
        return True, f"Déplacement effectué : {direction}", (i_nouveau, j_nouveau)
    else:
        return False, f"Erreur : Position hors limites pour {direction}", None

# Corps principal de l'application
col1, col2 = st.columns([2, 1])

with col1:
    st.header("📊 Matrice")
    
    if st.session_state.matrice is not None:
        # Affichage de la matrice avec style
        st.markdown("### Visualisation")
        
        # Créer un DataFrame pour un meilleur affichage
        import pandas as pd
        
        # Créer les labels des colonnes
        colonnes = [f"j={j}" for j in range(st.session_state.matrice.shape[1])]
        index = [f"i={i}" for i in range(st.session_state.matrice.shape[0])]
        
        df = pd.DataFrame(
            st.session_state.matrice,
            columns=colonnes,
            index=index
        )
        
        # Afficher avec style
        def style_cell(val):
            if val == "P":
                return 'background-color: #4CAF50; color: white; font-weight: bold; font-size: 20px; text-align: center;'
            else:
                return 'background-color: #f0f0f0; text-align: center;'
        
        styled_df = df.style.applymap(style_cell)
        st.dataframe(styled_df, use_container_width=True, height=400)
        
        # Informations sur la position
        if st.session_state.piece_position:
            i_pos, j_pos = st.session_state.piece_position
            st.info(f"📍 Position actuelle de la pièce : **Ligne {i_pos}, Colonne {j_pos}**")
        else:
            st.warning("⚠️ Aucune pièce placée. Utilisez la sidebar pour placer une pièce.")
    
    else:
        st.info("👈 Créez d'abord une matrice en utilisant la sidebar à gauche.")

with col2:
    st.header("🎯 Déplacements")
    
    if st.session_state.matrice is not None and st.session_state.piece_position is not None:
        i_actuel, j_actuel = st.session_state.piece_position
        
        st.markdown("### Choisir une direction")
        
        # Boutons de déplacement
        col_gh, col_dh = st.columns(2)
        col_gb, col_db = st.columns(2)
        
        with col_gh:
            if st.button("↖️ G-H\n(Gauche-Haut)", key="gh", use_container_width=True, 
                        help="i-1, j-1"):
                success, message, new_pos = deplacer_piece("G-H", i_actuel, j_actuel, st.session_state.matrice)
                if success:
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
        
        with col_dh:
            if st.button("↗️ D-H\n(Droite-Haut)", key="dh", use_container_width=True,
                        help="i-1, j+1"):
                success, message, new_pos = deplacer_piece("D-H", i_actuel, j_actuel, st.session_state.matrice)
                if success:
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
        
        with col_gb:
            if st.button("↙️ G-B\n(Gauche-Bas)", key="gb", use_container_width=True,
                        help="i+1, j-1"):
                success, message, new_pos = deplacer_piece("G-B", i_actuel, j_actuel, st.session_state.matrice)
                if success:
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
        
        with col_db:
            if st.button("↘️ D-B\n(Droite-Bas)", key="db", use_container_width=True,
                        help="i+1, j+1"):
                success, message, new_pos = deplacer_piece("D-B", i_actuel, j_actuel, st.session_state.matrice)
                if success:
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
        
        st.markdown("---")
        
        # Légende
        st.markdown("### 📖 Légende")
        st.markdown("""
        - **G-H** (Gauche-Haut) : i-1, j-1
        - **G-B** (Gauche-Bas) : i+1, j-1
        - **D-H** (Droite-Haut) : i-1, j+1
        - **D-B** (Droite-Bas) : i+1, j+1
        """)
        
    else:
        st.warning("⚠️ Placez d'abord une pièce sur la matrice pour pouvoir la déplacer.")

# Section d'information
st.markdown("---")
with st.expander("ℹ️ Comment utiliser cette application"):
    st.markdown("""
    1. **Créer la matrice** : Utilisez la sidebar pour définir les dimensions (n lignes × m colonnes) et cliquez sur "Créer/Reset Matrice"
    2. **Placer la pièce** : Définissez la position initiale (i, j) et cliquez sur "Placer la Pièce"
    3. **Déplacer la pièce** : Utilisez les boutons de direction pour déplacer la pièce en diagonale
    4. **Visualiser** : La matrice s'affiche avec la pièce en vert. La position actuelle est indiquée en bas de la matrice.
    
    **Note** : Le déplacement échouera si la nouvelle position sort des limites de la matrice.
    """)

