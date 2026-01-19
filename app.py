from flask import Flask, render_template, request
from model import recommend_products

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    recommendations = []
    if request.method == "POST":
        user_id = int(request.form["user_id"])
        recommendations = recommend_products(user_id)

    return render_template("index.html", recommendations=recommendations)

if __name__ == "__main__":
    app.run(debug=True)
