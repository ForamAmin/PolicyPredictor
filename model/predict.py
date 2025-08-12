
import pickle
import pandas as pd
#1) Importing ml model :
with open('model/model.pkl' , 'rb') as f:
    model = pickle.load(f)
#Version , rn manually giving , afterwards given by MLFlow
ML_VERSION = '1.0.0'
def predict_output(input : dict):
    input_df = pd.DataFrame(input)
    output = model.predict(input_df)[0]
    return output
    