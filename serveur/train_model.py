import pandas as pd
from pandas import read_csv
import os

try:
    chemin = os.path.join(os.path.dirname(__file__), 'pollution.csv')
    data= read_csv(chemin)
    data = data.dropna()

    print(f'DataFrame\n------------------------\n{data}')

    import warnings
    warnings.filterwarnings('ignore')

    from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score
    from sklearn.model_selection import train_test_split

    from sklearn.tree import DecisionTreeClassifier as DTC
    from sklearn.linear_model import LogisticRegression as LR
    from sklearn.naive_bayes import GaussianNB as NB
    from sklearn.neighbors import KNeighborsClassifier as KNN
    from sklearn.svm import SVC
    from sklearn.ensemble import AdaBoostClassifier as Ada
    from sklearn.discriminant_analysis import LinearDiscriminantAnalysis as LDA
    from sklearn.ensemble import RandomForestClassifier as RFC

    import pickle
   

    models=[]
    models.append(('DTree',DTC()))
    models.append(('LR',LR(solver='newton-cg')))
    models.append(('NaiveBays',NB()))
    models.append(('SVM-C',SVC()))
    models.append(('Ada',Ada()))
    models.append(('LDA',LDA()))
    models.append(('RandomForest',RFC()))
    models.append(('KNN',KNN(n_neighbors=10)))

    colonnes=['Temperature','Humidity','PM2.5','PM10','NO2','SO2','CO','Proximite_zones_industrielles','Densite_population','Qualite_air']
    data = data[colonnes]

    DataML=data.values

    X=DataML[:,:-1]
    Y=DataML[:,-1]

    Test=0.3

    x_train,x_test,y_train,y_test=train_test_split(X,Y,test_size=Test)

    
    if not os.path.exists("models"):
        os.makedirs("models")

    results=[]
    
    for nom,model in models:
        model.fit(x_train,y_train)
        y_pred=model.predict(x_test)
        accuracy=accuracy_score(y_test,y_pred)
        precision=precision_score(y_test,y_pred,average='weighted')
        recall=recall_score(y_test,y_pred,average='weighted')
        f1=f1_score(y_test,y_pred,average='weighted')
        print(f'{nom} -> Accuracy : {accuracy:.3f}, Precision : {precision:.3f}, recall : {recall:.3f}, F1 : {f1:.3f} ')
        results.append([nom,accuracy,precision,recall,f1])        
        pickle.dump(model, open(f'models/{nom}.pkl','wb'))
    print("Tous les modèles ont été sauvegardés dans /models ")
    
    df = pd.DataFrame(results,columns=['Model','Accuracy','Precision','Recall','F1'])


except Exception as e:
    print("Erreur :", e)
    
def get_results():
    return df