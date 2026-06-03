from pydantic import BaseModel

class DelayRequest(BaseModel):
    speed_kmh: float
    package_weight_kg: float
    drivers_performance_score: float
    route_distance_km: int
    dispatch_hour: int
    month: int
    dispatch_day_week: int
    vehicle_type: str

class DelayResponse(BaseModel):
    delay_mins: int
    
    
    
    
    
	
	
	

 