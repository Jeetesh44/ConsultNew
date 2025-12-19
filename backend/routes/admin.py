from flask import Blueprint, render_template, request, redirect
from models import mongo
from PIL import Image
import os

admin_bp = Blueprint("admin", __name__)

UPLOAD_FOLDER = "static/uploads"

@admin_bp.route("/")
def dashboard():
    return render_template("admin/dashboard.html")

# PROJECT MANAGEMENT
@admin_bp.route("/projects", methods=["GET", "POST"])
def projects():
    if request.method == "POST":
        image = request.files["image"]
        image_path = os.path.join(UPLOAD_FOLDER, image.filename)
        image.save(image_path)

        mongo.db.projects.insert_one({
            "name": request.form["name"],
            "description": request.form["description"],
            "image": image_path
        })
        return redirect("/admin/projects")

    projects = mongo.db.projects.find()
    return render_template("admin/projects.html", projects=projects)

# CLIENT MANAGEMENT
@admin_bp.route("/clients", methods=["GET", "POST"])
def clients():
    if request.method == "POST":
        mongo.db.clients.insert_one({
            "name": request.form["name"],
            "description": request.form["description"],
            "designation": request.form["designation"],
            "image": request.form["image"]
        })
        return redirect("/admin/clients")

    clients = mongo.db.clients.find()
    return render_template("admin/clients.html", clients=clients)

# CONTACT DETAILS
@admin_bp.route("/contacts")
def contacts():
    contacts = mongo.db.contacts.find()
    return render_template("admin/contacts.html", contacts=contacts)

# SUBSCRIBERS
@admin_bp.route("/subscribers")
def subscribers():
    subscribers = mongo.db.subscribers.find()
    return render_template("admin/subscribers.html", subscribers=subscribers)
