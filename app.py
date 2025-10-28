from flask import Flask, render_template, session, redirect, url_for, request
from data import LISTINGS, get_listing

app = Flask(__name__)
app.secret_key = "dev-only"

@app.context_processor
def inject_user():
    return {"current_user": session.get("username")}

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/listings")
def listings():
    return render_template("listings.html", listings=LISTINGS)

@app.route("/listing/<int:listing_id>")
def listing_detail(listing_id: int):
    listing = get_listing(listing_id)
    if not listing:
        return render_template("404.html"), 404
    session["last_viewed"] = listing_id
    return render_template("detail.html", listing=listing)

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = (request.form.get("username") or "").strip()
        if username:
            session["username"] = username
            return redirect(url_for("dashboard"))
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))

@app.route("/dashboard")
def dashboard():
    last_id = session.get("last_viewed")
    last_listing = get_listing(last_id) if last_id else None
    return render_template("dashboard.html", last_listing=last_listing)

if __name__ == "__main__":
    app.run(debug=True)
