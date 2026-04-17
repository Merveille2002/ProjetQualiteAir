import pickle

model_name = 'models/LR.pkl'
model=pickle.load(open(model_name,'rb'))

def pred_proba(data):
    data=data.values.astype(float)
    pred=int(model.predict(data)[0])
    prob=model.predict_proba(data)
    prob=prob[0][pred]
    return pred,prob

