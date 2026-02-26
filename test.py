from flask import *

# initialize flask
app=Flask(__name__)

# creat a route/end point
@app.route("/api/home")
def home():
    return jsonify({"Message":"welcome to home api"})

# create a route for products
@app.route("/api/product")
def product():
    return jsonify({"Message":"welcome to product api"})

# create a route for services
@app.route("/api/services")
def services():
    return jsonify({"Message":"welcome to services"})

# post method
@app.route("/api/calc",methods=["post"])
def calc():
    # request user imput
    num1=request.form["num1"]
    num2=request.form["num2"]

    sum=int(num1)+int(num2)

    # post method
@app.route("/api/mult",methods=["post"])
def mult():
    num1=request.form["num1"]
    num2=request.form["num2"]

    product=int(num1)*int(num2)
   
    

    return jsonify({"answer":product})
    return print(num2)

@app.route("/api/message")
def message():
    return jsonify({"message":"welcome to modcom"})







































app.run(debug=True)

