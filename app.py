from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    email = request.form.get("email")
    password = request.form.get("password")
    print(f"Email: {email} | Password: {password}", flush=True)
    return f"<h3>Received email: {email}</h3><p>Password: {password}</p><a href='/'>Go back</a>"

if __name__ == "__main__":
    app.run(debug=True)
