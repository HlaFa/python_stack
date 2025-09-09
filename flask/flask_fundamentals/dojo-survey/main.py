from flask import Flask, render_template,request
app = Flask(__name__)
@app.route('/')
def index():
    return render_template("index.html")

@app.route('/result', methods=['POST'])
def show_result():
    print(request.form)
    name_from_form = request.form['name']
    gender_from_form = request.form['gender']
    location_from_form=request.form['location']
    language_from_form=request.form['language']
    comment_from_form=request.form['comment']
    interests_from_form=request.form.getlist('interests')

    return render_template("show.html", name=name_from_form,gender=gender_from_form ,location=location_from_form,language=language_from_form,comment=comment_from_form,interests=interests_from_form)
if __name__ == "__main__":
    app.run(debug=True)
