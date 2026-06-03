from urllib import request, response

import pandas as pd
import numpy as np

import joblib
from xgboost import XGBRegressor

from domain.domain import DelayRequest, DelayResponse


class DelayService():
    def __init__(self):
        self.path_to_model = 'artifacts/xgb_logistics_finalized_model.pkl'
        self.model = self.load_artifact (self.path_to_model)

    def load_artifact(self, path_to_artifact):
        '''Load from the specified path.'''
        with open(path_to_artifact, 'rb') as f:
            artifact = joblib.load(f)
            
        return artifact
      
    def preprocess(self, request: DelayRequest) -> pd.DataFrame:
        data_dict = {
            'speed_kmh': request.speed_kmh,
            'package_weight_kg': request.package_weight_kg,
            'drivers_performance_score': request.drivers_performance_score,
            'route_distance_km': request.route_distance_km,
            'dispatch_hour': request.dispatch_hour,
            'month': request.month,
            'dispatch_day_week': request.dispatch_day_week,
            'vehicle_type': request.vehicle_type
        }
        
        data_dict['vehicle_type']=data_dict['vehicle_type'].lower()
        
        #encoding the vehicle type using one-hot encoding
        data_dict['vehicle_type_motorcycle'] = 1 if request.vehicle_type == 'motorcycle' else 0
        data_dict['vehicle_type_pickup'] = 1 if request.vehicle_type == 'pickup' else 0
        data_dict['vehicle_type_truck'] = 1 if request.vehicle_type == 'truck' else 0
        data_dict['vehicle_type_van'] = 1 if request.vehicle_type == 'van' else 0
    
        data = pd.DataFrame([data_dict])

        data=data.drop(columns=['vehicle_type'])

        return data
    
    def predict_delay(self, request: DelayRequest) -> DelayResponse:
        # Convert the request to a DataFrame
        data = self.preprocess(request)
        
        # Predict delay
        delay_prediction = self.model.predict(data)[0]
        
        response = DelayResponse(delay_mins=int(delay_prediction))
        return response

#test the service    
#if __name__ == "__main__":
    #service = DelayService()
  #  request = DelayRequest(speed_kmh=50, package_weight_kg=10, drivers_performance_score=80, route_distance_km=100, dispatch_hour=12, month=6, dispatch_day_week=3, vehicle_type='van')
   # response = service.predict_delay(request)
    #print(response)
    
    
    
#run: "python -m service.delay_service" before running the above code, make sure to have the model artifacts in the specified paths.