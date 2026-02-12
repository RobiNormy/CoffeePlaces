from flask import Flask,request,render_template,jsonify,flash,redirect,url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column
from sqlalchemy import Integer,String,Boolean
import os
app = Flask(__name__)
app.config['SECRET_KEY'] = os.urandom(24)
class Base(DeclarativeBase):
    pass

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///cafes.db'
db = SQLAlchemy(model_class=Base)
db.init_app(app)

class CoffeePlaces(db.Model):
    id:Mapped[int] = mapped_column(Integer,primary_key=True)
    name: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
    map_url: Mapped[str] = mapped_column(String(500), nullable=False)
    img_url: Mapped[str] = mapped_column(String(500), nullable=False)
    location: Mapped[str] = mapped_column(String(250), nullable=False)
    seats: Mapped[str] = mapped_column(String(250), nullable=False)
    has_toilet: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_wifi: Mapped[bool] = mapped_column(Boolean, nullable=False)
    has_sockets: Mapped[bool] = mapped_column(Boolean, nullable=False)
    can_take_calls: Mapped[bool] = mapped_column(Boolean, nullable=False)
    coffee_price: Mapped[str] = mapped_column(String(250), nullable=True)
    

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    cafes = CoffeePlaces.query.all()
    return render_template("index.html",cafes = cafes)

@app.route('/add',methods = ["GET","POST"])
def add_cafe():
    if request.method == "POST":
        new_coffe = CoffeePlaces(
            name = request.form["name"],
            map_url = request.form["map_url"],
            img_url = request.form["img_url"],
            location = request.form["location"],
            seats = request.form["seats"],
            has_toilet = bool(request.form.get('has_toilet')),
            has_wifi = bool(request.form.get('has_wifi')),
            has_sockets = bool(request.form.get('has_sockets')),
            can_take_calls = bool(request.form.get('can_take_calls')),
            coffee_price = request.form["coffee_price"]        
        )
        db.session.add(new_coffe)
        db.session.commit()
        return jsonify(response = {"Success":"Added Successfully"}),200

    return render_template("add.html")
@app.route("/delete/<int:cafe_id>",methods = ["POST"])
def delete_cafe(cafe_id):
    cafe = db.session.get(CoffeePlaces,cafe_id)
    if cafe:
        db.session.delete(cafe)
        db.session.commit()
        return jsonify (response = {"Success":"Deleted successfully"})
    else:
        return jsonify (response = {"Error":"Cafe not found"}),404
    
@app.route('/admin')
def admin_page():
    cafes = CoffeePlaces.query.all()
    return render_template ("admin.html",cafes = cafes )

if __name__ == "__main__":
    app.run(debug=True)

