from flask import Flask, render_template

app = Flask(__name__)
@app.route('/')
def hello():
    return "Hello  >>>>> use play or play/(x) or /play(x,color)"
@app.route('/play')
def play_level_one():
    return render_template("play.html",times=3, color="#9fc5f8",level=1)
@app.route('/play/<int:times>')
def play_level_two(times):
    return render_template("play.html",times=times, color="#9fc5f8",level=2)
@app.route('/play/<int:times>/<color>')
def play_level_three(times,color):
    return render_template("play.html",times=times, color=color,level=3)

if __name__ == "__main__":
    app.run(debug=True)
