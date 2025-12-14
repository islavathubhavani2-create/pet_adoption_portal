from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# Example table for pets
class Pet(db.Model):
    __tablename__ = 'pets'  # Table name in Oracle

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer)
    type = db.Column(db.String(50))
    breed = db.Column(db.String(100))

    def __repr__(self):
        return f"<Pet {self.name}>"
