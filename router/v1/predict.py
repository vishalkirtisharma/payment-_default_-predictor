from fastapi import APIRouter,Depends
from model.ML import Prediction
from db.schemas import CreditData
from auth.jwt import oauth2_bearer

router = APIRouter(prefix='/predict',tags=['ML'])

ann = Prediction()
ann.load_predict_model('ANN.keras')

logistic = Prediction()
logistic.load_predict_model('Logistic_Model.pkl')

rfc = Prediction()
rfc.load_predict_model('Random_Forest_Model.pkl',is_scaled_require=False)

@router.post('/ann')
def predict_ann(data:CreditData,token:str=Depends(oauth2_bearer)):
    data= data.model_dump()
    ann.load_data(data)
    r = ann.predict_result()
    
    # Convert to JSON-friendly format
    if hasattr(r, "tolist"):
        r = r.tolist()
    r = 'Yes' if r and r[0] != 0 else 'No'
    return {"prediction": r}





@router.post('/logistic')
def predict_logistic(data:CreditData,token:str=Depends(oauth2_bearer)):            
    data = data.model_dump()            
    logistic.load_data(data)
    r = logistic.predict_result()

    # Convert to JSON-friendly format
    if hasattr(r, "tolist"):
        r = r.tolist()
    r = 'Yes' if r and r[0] != 0 else 'No'
    return {"prediction": r}


@router.post('/random-forest')
def predict_random_forest(data:CreditData,token:str=Depends(oauth2_bearer)):
    data = data.model_dump()            
   
    rfc.load_data(data)
    r = rfc.predict_result()
    
    # Convert to JSON-friendly format
    if hasattr(r, "tolist"):
        r = r.tolist()

    r = 'Yes' if r and r[0] != 0 else 'No'
    return {"prediction": r}
