from flask import Flask, render_template, request, redirect
app = Flask(__name__)  

@app.route('/')         
def index():
    return render_template("index.html")

@app.route('/checkout', methods=['POST'])         
def checkout():
    print(request.form)
    strawberry_qty=int(request.form['strawberry'])
    raspberry_qty=int(request.form['raspberry'])
    apple_qty=int(request.form['apple'])
    first_name= request.form['first_name']
    last_name=request.form['last_name']
    student_id=request.form['student_id']

    total= strawberry_qty+raspberry_qty+apple_qty
    print(total)
    print(f"Charging {first_name} for {total} fruits.")
    return render_template("checkout.html",strawberry= strawberry_qty,raspberry=raspberry_qty,apple=apple_qty,fname=first_name,lname=last_name,st_id=student_id,total=total)

@app.route('/fruits')         
def fruits():
    return render_template("fruits.html")

if __name__=="__main__":   
    app.run(debug=True)    