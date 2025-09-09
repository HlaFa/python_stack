from flask import Flask,render_template,redirect,session,request
import random
from datetime import datetime

app=Flask(__name__)
app.secret_key="axsosAcademy"

gold_map ={
    "farm":(10,20),
    "cave":(5,10),
    "house":(2,5),
    "casino":(-50,50)
}

@app.route("/")
def index():
    if "gold" not in session:
        session["gold"] =0
        session["activities"]=[]
        session["moves"]=0

    return render_template("index.html",gold=session["gold"],activities=session["activities"])   

@app.route("/process_money", methods=["POST"]) 
def process_money():
    building =request.form["building"]
    if building in gold_map:
        min_gold,max_gold=gold_map[building]
        earned=random.randint(min_gold,max_gold)
        session["gold"] +=earned
        session["moves"] +=1

    currentTime=datetime.now().strftime("%Y/%m/%d %I:%M %p") 
    if earned >= 0:
        color="green"   
        message=f"Earned {earned} golds from the {building}! ({currentTime})" 
    else:
        color="red"   
        message=f"Entered a {building} and lost {abs(earned)} golds... Ouch! ({currentTime})"   
    session["activities"].insert(0,{"message":message,"color":color})
    return redirect("/")
    
@app.route("/reset")  
def reset():
    session.clear()  
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)