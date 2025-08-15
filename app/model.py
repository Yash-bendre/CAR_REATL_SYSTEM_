from app import db

class Cars(db.Model):
    __tablename__ = 'Cars' 
    id= db.Column(db.Integer,primary_key=True)
    brand = db.Column(db.String(200), nullable=False)
    model = db.Column(db.String(100), nullable=False)  
    price_per_day= db.Column(db.Float)
    available = db.Column(db.Boolean, default=True)  
    
class Booking(db.Model):
    __tablename__ = 'Booking' 
    id= db.Column(db.Integer,primary_key=True)
    customer_name = db.Column(db.String(200), nullable=False)
    car_id = db.Column(db.Integer,db.ForeignKey('Cars.id'))  
    days= db.Column(db.Integer)
    total_price = db.Column(db.Float)  
    


