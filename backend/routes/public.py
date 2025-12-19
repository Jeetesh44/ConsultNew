from flask import Blueprint, render_template, request, redirect
from models import mongo

public_bp = Blueprint("public", __name__)

# Landing Page
@public_bp.route("/")
def landing():
    projects = mongo.db.projects.find()
    clients = mongo.db.clients.find()
    return render_template(
        "landing.html",
        projects=projects,
        clients=clients
    )

# Contact Form Submit
@public_bp.route("/contact", methods=["POST"])
def contact():
    mongo.db.contacts.insert_one({
        "full_name": request.form.get("full_name"),
        "email": request.form.get("email"),
        "mobile": request.form.get("mobile"),
        "city": request.form.get("city")
    })
    return redirect("/")

# Newsletter Subscribe
@public_bp.route("/subscribe", methods=["POST"])
def subscribe():
    mongo.db.subscribers.insert_one({
        "email": request.form.get("email")
    })
    return redirect("/")
