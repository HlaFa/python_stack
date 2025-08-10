from flask import Flask 
app = Flask(__name__)   
@app.route('/')         
def hello_world():
    return 'Hello World!' 
@app.route('/Champion')
def champion():
    return 'Champion!' 
@app.route('/say/<name>')
def sayName(name):
    return 'Hi ' + name +'!'
@app.route('/repeat/<num>/<word>')
def repeat(num,word):
    return (word + ' ') * int(num)
@app.errorhandler(404)
def errorMessage(e):
    return "Sorry! No response. Try again." 
if __name__=="__main__":
      app.run(debug=True)  

