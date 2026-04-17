from flask import Flask,request,jsonify
import pandas as pd
import pickle
import os

app=Flask(__name__)

@app.route('/model',methods=['POST'])

def get_info():

    data=request.get_json(force=True)   
    analyse = data['data']
    model_name = data['model']
    colonnes=['Temperature','Humidity','PM2.5','PM10','NO2','SO2','CO','Proximite_zones_industrielles','Densite_population']
    new_data=pd.DataFrame([analyse])[colonnes]   
    model_path = f"models/{model_name}.pkl"

    if not os.path.exists(model_path):
        return jsonify({'error':'Modèle introuvable'})

    model = pickle.load(open(model_path,'rb'))
    data_val = new_data.values.astype(float)
    pred=int(model.predict(data_val)[0])
    prob=model.predict_proba(data_val)[0][pred]

    print(f'{model_name} -> pred:{pred} --> proba:{round(prob*100,2)} %')

    dict_result={'class':pred,'proba':prob}

    return jsonify(dict_result)

if __name__=='__main__':
    app.run(debug=True,port=5000)