from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

expenses = []  # temporary storage, resets when the server restarts

@app.route("/")
def home():
    return render_template("index.html", expenses=expenses)

@app.route("/add", methods=["POST"])
def add():
    title = request.form["title"]
    amount = float(request.form["amount"])
    category = request.form["category"]
    expenses.append({"title": title, "amount": amount, "category": category})
    return redirect(url_for("home"))

if __name__ == "__main__":
    app.run(debug=True)