
from sqlalchemy import Integer, Column, String, ForeignKey
from sqlalchemy.orm import relationship
from .database import model_base


class Model_Booking (model_base):
    __tablename__ = "Booking"
    id =Column(Integer, primary_key = True)
    driver_id= Column(Integer, ForeignKey("Driver.id") )
    car_id = Column(Integer, ForeignKey("Car.id") )

class Model_Fleet(model_base):
    __tablename__ = 'Fleet'
    id = Column(Integer, primary_key = True, )
    name = Column(String(100), nullable= False)
    
class Model_Driver (model_base):
    __tablename__ = 'Driver'
    id = Column(Integer, primary_key = True )
    name = Column(String(100), nullable = False)
    status = Column(String(20), nullable = False)
    fleet_id = Column(Integer, ForeignKey("Fleet.id")) 
    sth_new_vcl = relationship("Model_Car",secondary="Booking", back_populates= 'sth_new')

class Model_Car (model_base):
    __tablename__ = 'Car'
    id = Column(Integer, primary_key = True )
    license_plate = Column(String(100), nullable = False)
    status = Column(String(20), nullable = False)
    sth_new = relationship("Model_Driver", secondary="Booking", back_populates= 'sth_new_vcl')


# mối quan hệ : 
#______________________________________________________________________
#    Fleet – Driver : 1-N vì driver có khóa ngoại liên kết với fleet
#    Driver – Car   : N-N vì mỗi tx lái được nhiều xe, mỗi xe có thể có nhiều người lái 
