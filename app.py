from flask import Flask, redirect, render_template, request  # added redirect

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    email = request.form.get("email")
    password = request.form.get("password")
    print(f"Email: {email} | Password: {password}", flush=True)
    return redirect("https://open.spotify.com")  # redirects to Spotify after submit

if __name__ == "__main__":
    app.run(debug=True)
