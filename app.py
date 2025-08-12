from fastapi import FastAPI
from pydantic import BaseModel,computed_field,Field,field_validator
from typing import Literal,Annotated
from fastapi.responses import JSONResponse 
import pandas as pd 
#Here input the schema 
from schema.input import UserInput
from config.city_tier import tier_1_cities,tier_2_cities
#Import the predict function 
from model.predict import predict_output,model,ML_VERSION
from schema.response import PredictionResponse
#2) The start of endpoints :
app = FastAPI()

        
#5) Creating endpoint !
@app.get('/')
def home():
    return {"message": "Hey, go to the /predict endpoint to make a prediction!"}

#Machine readable :
@app.get('/health')
def health_check():
    return {'status' : 'ok',
            'version' : ML_VERSION,
            'model_loaded' : model is not None
            }

@app.post('/predict',response_model=PredictionResponse)
def predict(input : UserInput):
    #input here is pydantic object with both use inputs and computed fields
    input_df = pd.DataFrame([{
        'bmi':input.bmi,
        'lifestyle_risk' : input.lifestyle_risk,
        'age_group' : input.age_group,
        'city_tier' : input.city_tier,
        'income_lpa' : input.income_lpa,
        'occupation' : input.occupation
    }])
    # Calls the model prediction function :
    try:
        prediction = predict_output(input_df)
        return PredictionResponse(
        predicted_category=prediction)
    except Exception as e:
        return JSONResponse(status_code=500 , content=str(e))



