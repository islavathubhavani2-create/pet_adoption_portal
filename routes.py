from flask import render_template, request, redirect, url_for
from main import app, db
from models import Pet, User, AdoptionApplication

@app.route('/')
def index():
    pets = Pet.query.all()
    return render_template('index.html', pets=pets)

@app.route('/apply/<int:pet_id>', methods=['GET', 'POST'])
def apply(pet_id):
    if request.method == 'POST':
        user = User(name=request.form['name'], email=request.form['email'])
        db.session.add(user)
        db.session.commit()
        app = AdoptionApplication(pet_id=pet_id, user_id=user.id)
        db.session.add(app)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('apply.html', pet_id=pet_id)

@app.route('/admin')
def admin():
    pets = Pet.query.all()
    applications = AdoptionApplication.query.all()
    return render_template('admin.html', pets=pets, applications=applications)
