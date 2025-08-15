from flask import Flask,url_for,redirect,session,render_template,flash,Blueprint,request
from app import db
from app.model import Cars,Booking

car_bp=Blueprint('car',__name__)

@car_bp.route('/')

def Home():
    if 'user' not in session:
        return redirect(url_for('auth.login'))
    
    cars=Cars.query.all()
    return render_template('Home.html',cars=cars)


@car_bp.route("/book/<int:car_id>", methods=["GET", "POST"])
def book_car(car_id):
    car = Cars.query.get_or_404(car_id)

    if request.method == "POST":
        try:
            days = int(request.form.get('days', 0))
        except ValueError:
            days = 0

        if days <= 0:
            flash("Please enter a valid number of days.", "error")
            return redirect(url_for('car.book_car', car_id=car_id))

        name = request.form.get('name', 'Unknown')
        total_price = days * car.price_per_day

        car.available = False
        db.session.commit()

        flash(f"Car '{car.model}' booked for {days} days by {name}. Total price: ₹{total_price}", "success")
        return redirect(url_for('car.Home'))

    return render_template("book.html", car=car)


@car_bp.route('/admin',methods=['GET','POST'])

def add_cars():
    if request.method=='POST':
        brand=request.form['brand']
        model=request.form['model']
        price_per_day=int(request.form['price_per_day'])
        new_car=Cars(brand=brand,model=model,price_per_day=price_per_day,available=True)
        db.session.add(new_car)
        db.session.commit()
        flash("Car Added Successfully",'New-Car-Add')
        return redirect(url_for('car.add_cars'))
    
    cars=Cars.query.all()
    return render_template('admin_car.html',cars=cars)
        
@car_bp.route('/return/<int:car_id>',methods=['GET','POST'])

def return_car(car_id):
    car = Cars.query.get_or_404(car_id)
    
    if car.available:
        flash("This car is already available.", "info")
        return redirect(url_for('car.Home')) 
    
    car.available = True
    db.session.commit()
    
    flash(f"{car.model} has been returned and is now available for booking.", "success")
    return redirect(url_for('car.Home'))
       
@car_bp.route("/delete_car/<int:car_id>", methods=["POST"])
def delete_car(car_id):
    car = Cars.query.get_or_404(car_id)
    db.session.delete(car)
    db.session.commit()
    return redirect(url_for("car.add_cars")) 