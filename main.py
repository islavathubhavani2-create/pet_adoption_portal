from flask import Flask, request, render_template, redirect, url_for
import oracledb

app = Flask(__name__)

# ------------------ ORACLE THICK MODE ------------------
# Make sure the path is correct to your Instant Client
oracledb.init_oracle_client(lib_dir=r"C:\instantclient-basic-windows.x64-21.13.0.0.0dbru")

# Connect to Oracle
conn = oracledb.connect(user="system", password="your_password", dsn="localhost/XE")
cursor = conn.cursor()

# ---------------------- ROUTES ----------------------

@app.route('/')
def home():
    cursor.execute("SELECT id, name, age, type, breed FROM pets")
    pets = cursor.fetchall()
    return render_template('home.html', pets=pets)

@app.route('/users')
def list_users():
    cursor.execute("SELECT id, fullname, email, username FROM users")
    users = cursor.fetchall()
    return render_template('users.html', users=users)

@app.route('/applications')
def list_applications():
    cursor.execute("""
        SELECT a.id, u.fullname, p.name, a.status
        FROM adoption_applications a
        JOIN users u ON a.user_id = u.id
        JOIN pets p ON a.pet_id = p.id
    """)
    applications = cursor.fetchall()
    return render_template('applications.html', applications=applications)

# ---------------------- RUN APP ----------------------

if __name__ == '__main__':
    app.run(debug=True)
