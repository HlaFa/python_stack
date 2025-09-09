from flask import Flask,render_template,session,redirect,request
app=Flask(__name__)
app.secret_key="axsos_academy"
@app.route('/')
def index():
    if 'count' not in session:
        session['count'] =0
        session['visits'] =0
    session['count'] +=1
    session['visits'] +=1
    return render_template("index.html",count=session['count'],visits=session['visits'])  
  
@app.route('/destroy_session')
def destroy_session():
    session.clear()
    return redirect('/')

@app.route('/increment_by_two')
def increment_by_two():
    session['count'] +=1
    return redirect('/')

@app.route('/increment_by_form',methods=['POST'])
def increment_by_form():
    try:
        amount = int(request.form['amount'])-1
    except (ValueError):
           amount = 1 
    session['count'] +=amount
    return redirect('/')

@app.route('/reset_counter')
def reset():
     session['count'] =0
     return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)


