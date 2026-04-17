import warnings
warnings.filterwarnings('ignore')
import streamlit as st
import pandas as pd
from user import user_input
import json,requests
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'serveur')))
import train_model

url='http://127.0.0.1:5000/model'


def main():
    st.set_page_config(page_title='Qualité de l’air')
    
    menu = st.sidebar.selectbox("Menu", ["Accueil","Apprentissage & Comparaison","Prédiction",])
    
    if menu == "Accueil":
        st.title(':blue[Projet Qualité de l’air]')
        st.write("""
        # :red[Application de prédiction:]
        Cette application permet de prédire la qualité de l’air à partir de données environnementales.
        
        Objectif :
        - Analyser les données de pollution
        - Prédire le niveau de qualité de l’air
        """)

        st.subheader("Charger le fichier pollution.csv")
        file = st.file_uploader("Choisir un fichier CSV")

        if file is not None:
            data = pd.read_csv(file)
            st.write(data.head())
            
    elif menu == "Apprentissage & Comparaison":
        
        st.title(" Apprentissage et comparaison")
        choix = st.multiselect(
            "Choisir modèles", 
            ["DTree","LR","NaiveBays","SVM-C","Ada","LDA","RandomForest","KNN"]
        )

        if st.button("Lancer apprentissage"):

            try:
                df = train_model.get_results()  

                if choix:
                    df = df[df["Model"].isin(choix)]

                st.write(df)

                if not df.empty:
                    st.bar_chart(df.set_index("Model")[["Accuracy"]])

                st.success("Modèles entraînés et sauvegardés dans /models ")             

            except Exception as e:
                st.error(f"Erreur lors de l'apprentissage : {e}")
               
    elif menu == "Prédiction":

        st.title(':blue[Prédiction de la qualité de l’air]')

        st.write("""
        # :red[Application de prédiction:]
        ## Cette Application prédit la qualité d’air
        """)
      
        modele = st.selectbox(
            "Choisir modèle",
            ["LR","DTree","NaiveBays","SVM-C","Ada","LDA","RandomForest","KNN"]
        )

        st.sidebar.header('Entrer les analyses : ')
        analyse = user_input()
        st.write(analyse)

        if st.button("Prédire"):

            try:
               
                payload = {
                    "data": analyse,
                    "model": modele
                }

                rep = requests.post(url, json=payload)
                dict_reponse = rep.json()

                if 'error' in dict_reponse:
                    st.error(f"Erreur serveur : {dict_reponse['error']}")
                    return

                pred = dict_reponse['class']
                prob = dict_reponse['proba']

                
                if pred==0:
                    st.write('## :green[Bonne qualité] :grin:')
                elif pred==1:
                    st.write('## :orange[Modérée] :smile:')
                elif pred==2:
                    st.write('## :red[Mauvaise] :angry:')
                else:
                    st.write('## :yellow[Dangereuse] :warning:')

                st.write(f'## Probabilité : {round(prob*100,2)} %')

            except Exception as e:
                st.error(f"Erreur : {e}")

       
        st.subheader("Ou charger un fichier CSV")

        file = st.file_uploader("Charger fichier CSV")

        if file is not None:
            data = pd.read_csv(file)
            st.write(data.head())

if __name__=='__main__':
        main()
