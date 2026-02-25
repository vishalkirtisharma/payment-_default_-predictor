import joblib
from tensorflow.keras.models import load_model
import pandas as pd

import os


model = 'model'
version = 'v1'

# Disable oneDNN optimizations
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"

# Optional: reduce other TF info logs
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'  # only warnings and errors


class Prediction:
    __slots__ = (
        "_Prediction__df",
        "_Prediction__model",
        "_Prediction__scaled_df",
        "_Prediction__scaler",
        "_Prediction__is_keras",
        "_Prediction__is_scaled_require"
    )

    def __init__(self):
        
        self.__df = None
        self.__model = None
        self.__scaled_df = None
        self.__scaler = None
        self.__is_keras = False
        self.__is_scaled_require = False

    def load_predict_model(self, model_path, is_scaled_require=True):
        self.__is_scaled_require = is_scaled_require
        
        model_path = os.path.join(model,version,model_path)
        
        if model_path.endswith(".keras"):
            self.__model = load_model(model_path)
            self.__is_keras = True
        else:
            self.__model = joblib.load(model_path)

        if self.__is_scaled_require:
            self.load_scaler(os.path.join( 'model','scaler.pkl'))
            # self.scaler_transform() 
        

    def load_scaler(self, scaler_path):
        self.__scaler = joblib.load(scaler_path)


    def load_data(self,df):
        self.__df  = pd.DataFrame([df])

        if self.__is_scaled_require:
            self.scaler_transform() 
        
    def scaler_transform(self):
        if self.__scaler is None:
            raise ValueError("Scaler not loaded.")

        self.__scaled_df = self.__scaler.transform(self.__df)

    def predict_result(self, threshold=0.5):

        if self.__model is None:
            raise ValueError("Model not loaded.")

        if self.__is_scaled_require:
            if self.__scaled_df is None:
                raise ValueError("Data not scaled.")
            data = self.__scaled_df
        else:
            data = self.__df

        preds = self.__model.predict(data)

        if self.__is_keras:
            preds = (preds >= threshold).astype(int)

        return preds