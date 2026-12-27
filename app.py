from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from utils import return_response , ApiError
from datetime import datetime, timezone

# intialise the flask app
app = Flask(__name__)

# We want to connect out flask app to the database by providing the URI in the app config
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///notes.db"

# We are initialising the SQL app in our db
db  = SQLAlchemy(app)


# Creating a database
class Notes(db.Model):
        _id = db.Column(db.Integer, primary_key=True)
        title = db.Column(db.String(40), nullable=False)
        content = db.Column(db.Text)
        is_pinned = db.Column(db.Boolean, default=False)
        created_at = db.Column(
            db.DateTime(timezone=True), 
            default= lambda : datetime.now(timezone.utc)
        )
        
        category_id = db.Column(
            db.Integer,
            db.ForeignKey("categories._id")
            )

        category = db.relationship("Categories", back_populates="notes")

class Categories(db.Model):
        _id = db.Column(db.Integer, primary_key=True)
        category_type = db.Column(db.String(40), nullable=False)
        created_at = db.Column(
            db.DateTime(timezone=True), 
            default = lambda : datetime.now(timezone.utc)
        )

        notes = db.relationship("Notes", back_populates="categories")


# We are creating all the missing tables in our db
with app.app_context():
    db.create_all()

@app.get("/")
def home():
    try:
        return jsonify(return_response("All Good")),200
    
    except Exception as error:
        raise ApiError(f"{error}", 500)

# Cerate notes
@app.post("/notes")
def create_note():
    try:
        data = request.form
        
        title = data.get("title")
        content = data.get("content")
        category_id = data.get("category_id", type=int)

        if not title  or not title.strip():                   
            raise ApiError("Invalid title !",400)

        category = db.session.get(Categories, category_id)

        if category is None:
            raise ApiError("Category Doesn't exist !",400)            

        
        try:
            note = Notes(title=title,content=content, category=category)

            db.session.add(note)
            db.session.commit()
            return jsonify(return_response("Note added")),201

        except Exception as e:
            db.session.rollback()
            raise 

    
    except Exception as error:
        raise 

# Edit notes
@app.put("/notes/<int:_id>")
def edit_notes(_id):
    try:
        data = request.form
        none_list = []
        
        for each_item in data.values():
            if not each_item:
                none_list.append(each_item)

        if len(data) == len(none_list):
            raise ApiError("All fields Empty", 400)

        try:
            note = db.session.get(Notes,_id)
            note.title = data.get("title")
            note.content = data.get("content")            

            db.session.commit()
            return jsonify(return_response("Note updated")), 200
        
        except Exception as E:
            db.session.rollback()
            raise
    except Exception as E:
            raise ApiError(f"{E}", 500)

# 

@app.errorhandler(ApiError)
def handle_err(err_obj):
    return jsonify({
        "error": str(err_obj),        
    }),err_obj.status_code
