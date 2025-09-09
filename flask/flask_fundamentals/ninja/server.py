from flask import Flask, render_template, request, redirect, session
import random
from datetime import datetime

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Needed for session

@app.route("/")
def index():
    # Initialize session variables if not set
    if "gold" not in session:
        session["gold"] = 0
    if "activities" not in session:
        session["activities"] = []
    return render_template("index.html", gold=session["gold"], activities=session["activities"])

@app.route("/process_money", methods=["POST"])
def process_money():
    building = request.form["building"]
    
    # Gold ranges for each building
    gold_map = {
        "farm": random.randint(10, 20),
        "cave": random.randint(5, 10),
        "house": random.randint(2, 5),
        "casino": random.randint(-50, 50)
    }

    gold_earned = gold_map[building]
    session["gold"] += gold_earned

    # Format activity message
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    if gold_earned >= 0:
        message = f"<p style='color:green;'>Earned {gold_earned} gold from the {building}! ({timestamp})</p>"
    else:
        message = f"<p style='color:red;'>Entered a {building} and lost {abs(gold_earned)} gold... Ouch! ({timestamp})</p>"

    # Insert newest activity at the top (Sensei bonus)
    session["activities"].insert(0, message)

    return redirect("/")

@app.route("/reset")
def reset():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
