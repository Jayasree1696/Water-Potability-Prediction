from datetime import datetime
from sqlalchemy import Column, Integer, Float, String, Boolean, DateTime
from database import Base

class WaterTest(Base):
    __tablename__ = "water_tests"
    id = Column(Integer, primary_key=True, index=True)
    village = Column(String, index=True)
    ph = Column(Float); hardness = Column(Float); solids = Column(Float)
    chloramines = Column(Float); sulfate = Column(Float); conductivity = Column(Float)
    organic_carbon = Column(Float); trihalomethanes = Column(Float); turbidity = Column(Float)
    potable = Column(Boolean)
    probability = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)