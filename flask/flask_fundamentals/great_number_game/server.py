from flask import Flask , session , redirect , render_template ,request ,url_for
import random

app= Flask(__name__)
app.secret_key ="axsosAcademy"

@app.route('/')
def index():
    if 'number' not in session:
        session['number'] = random.randint(1,100)
        session['message'] =None
        session['attempt'] =0
        session['gameOver'] = False
        session['color'] =None

    return render_template('index.html' , message = session.get('message')  , attempt = session.get('attempt',0) , gameOver= session.get('gameOver',False), color = session.get('color'))
    

@app.route('/guess' , methods=['POST'])
def guess():
    if session.get('gameOver'):
        return redirect('/')
    
    
    guess = int(request.form['guess'])
    number = session['number']
    session['attempt'] += 1
    print(f"////////////////////////// {number} //////////////////",)


    if(guess < number):
        session['message'] = "Too Low !"  
        session['color'] = 'red'
        


    elif(guess > number):
        session['message'] = "Too High!"
        session['color'] = 'red' 

    else:
        session['message'] =  f"Correct! The number was {number}"
        session['gameOver'] = True
        session['color'] = 'green'


    if session['attempt'] >= 5 and not session['gameOver']:
        session['message'] =  f"You Lose! The number was {session['number']}." 
        session['color'] = 'red'
        session['gameOver'] =True
    
    return redirect('/')  

@app.route('/reset')
def reset():
    session.clear()
    return redirect('/')  


leaderboard= []
@app.route('/submit_name' , methods=['POST'])
def submit_name():
    winnerName = request.form['name']
    leaderboard.append({"name": winnerName , "attempt":session['attempt']})
    return redirect(url_for('leaderBoard'))


@app.route('/leaderboard')
def leaderBoard():
    return render_template("leaderboard.html", leaderboard=leaderboard)




if __name__ == "__main__":
    app.run(debug=True)
