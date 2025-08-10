from flask import Flask, render_template

app = Flask(__name__)
@app.route('/')
def defaultCheckboard():
    return render_template("index.html",rows=8,cols=8,color1="red",color2="#01060c")
@app.route('/<int:row>')
def checkboardRows(row):
    return render_template("index.html",rows=row,cols=8,color1="blue",color2="#01060c")
@app.route('/<int:row>/<int:col>')
def checkboardRowsAndCols(row,col):
    return render_template("index.html",rows=row,cols=col,color1="green",color2="white")
@app.route('/<int:row>/<int:col>/<color1>/<color2>')
def checkboard(row,col,color1,color2):
    return render_template("index.html",rows=row,cols=col,color1=color1,color2=color2)

if __name__ == "__main__":
    app.run(debug=True)
