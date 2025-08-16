from flask import Flask,render_template
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
  pass

db = SQLAlchemy(model_class=Base)

app=Flask(__name__)
# configure the SQLite database, relative to the app instance folder
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///cafes.db"
# initialize the app with the extension
db.init_app(app)

with app.app_context():
    db.reflect()

# From the default bind key
class Cafe(db.Model):
    __table__ = db.metadata.tables["cafe"]

@app.route('/')
def home():
    rows=db.session.query(Cafe).all()
    return render_template('index.html',rows=rows)

if __name__=="__main__":
    app.run(debug=True)