from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    user_text = request.form.get("message")
    print(f"Received: {user_text}", flush=True)
    return f"<h3>Flask received: {user_text}</h3><a href='/'>Go back</a>"

if __name__ == "__main__":
    app.run(debug=True)
