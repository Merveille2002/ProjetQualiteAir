#  Projet : Prédiction de la Qualité de l’Air

##  Description

Cette application permet de prédire le niveau de qualité de l’air à partir de données environnementales (Température, CO, NO2, etc.).

Le projet est composé de :

* Une interface utilisateur développée avec Streamlit
* Une API backend avec Flask
* Plusieurs modèles de Machine Learning (scikit-learn)

---

##  Installation

### 1. Cloner le projet

```terminal
git clone <https://github.com/Merveille2002/ProjetQualiteAir>
cd Projet2QualiteAir
```

### 2. Créer un environnement virtuel

```terminal
python -m venv env
env\Scripts\activate
```

### 3. Installer les dépendances

```terminal
pip install -r requirements.txt
```

---

##  Exécution du projet

### 1. Lancer l’apprentissage (obligatoire)

```terminal
python serveur/train_model.py
```

Cela génère les modèles dans :

```
serveur/models/
```

---

### 2. Lancer le serveur Flask

```terminal
python serveur/serveur.py
```

---

### 3. Lancer l’application Streamlit

```terminal
streamlit run client/app.py
```

---

##  Fonctionnalités

###  Page Accueil

* Présentation du projet
* Chargement du fichier pollution.csv

###  Apprentissage & Comparaison

* Comparaison de plusieurs modèles :

  * Logistic Regression (LR)
  * Decision Tree (DTree)
  * KNN
  * SVM
  * RandomForest, etc.
* Affichage :

  * Accuracy
  * Precision
  * Recall
  * F1-score
* Graphique comparatif
* Sauvegarde automatique des modèles

---

###  Prédiction

* Entrée manuelle des données
* Choix du modèle
* Prédiction en temps réel :

  * Bonne
  * Modérée
  * Mauvaise
  * Dangereuse
* Affichage de la probabilité

---

##  API (Flask)

### POST /model

####  Requête :

```json
{
  "data": {
    "Temperature": 25,
    "Humidity": 50,
    "PM2.5": 30,
    "PM10": 80,
    "NO2": 20,
    "SO2": 10,
    "CO": 1,
    "Proximite_zones_industrielles": 5,
    "Densite_population": 300
  },
  "model": "LR"
}
```

####  Réponse :

```json
{
  "class": 1,
  "proba": 0.87
}
```

---



---

##  Résultat

Le projet permet de :

* Comparer plusieurs modèles de Machine Learning
* Choisir le modèle le plus performant
* Effectuer des prédictions en temps réel via une interface web

---
