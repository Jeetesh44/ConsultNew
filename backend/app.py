from flask import Flask
from dotenv import load_dotenv
import os

from models import mongo
from routes.public import public_bp
from routes.admin import admin_bp

load_dotenv()  # now it will work

app = Flask(__name__)

print("MONGO_URI =", os.getenv("MONGO_URI"))  # debug

app.config["MONGO_URI"] = os.getenv("MONGO_URI")

mongo.init_app(app)

app.register_blueprint(public_bp)
app.register_blueprint(admin_bp, url_prefix="/admin")

if __name__ == "__main__":
    app.run(debug=True)
