from flask import Flask, render_template, request, redirect, url_for, flash, session
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
import os
from database import get_db_connection, create_users_table
import urllib.parse

# ------------- Flask Setup ------------- #
app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "supersecretkey")

# File uploads
app.config['UPLOAD_FOLDER'] = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

create_users_table()

# ---------------- Helpers ---------------- #
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ---------------- Routes ---------------- #
@app.route('/')
def home():
    return render_template('index.html')


@app.route('/signup', methods=['GET','POST'])
def signup():
    if request.method == 'POST':

        # form values
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        email = request.form['email']
        gender = request.form['gender']
        phone = request.form['phone']
        password = request.form['password']
        confirm = request.form['confirm_password']
        state = request.form['state']
        address = request.form['address']

        if password != confirm:
            flash("Passwords do not match!", "error")
            return redirect(url_for('signup'))

        hashed = generate_password_hash(password)

        # Upload file
        profile_pic = None
        if "pic" in request.files:
            file = request.files['pic']
            if file and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
                profile_pic = filename

        # Insert DB
        conn = get_db_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("""
                INSERT INTO users
                (first_name,last_name,email,gender,phone,password,state,address,profile_pic)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)
            """, (first_name, last_name, email, gender, phone, hashed, state, address, profile_pic))
            conn.commit()

            flash("Account created successfully!", "success")
            return redirect(url_for('login'))

        except Exception as e:
            flash(f"Error: {e}", "error")
            return redirect(url_for('signup'))

        finally:
            cursor.close()
            conn.close()

    return render_template('create.html')


@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users WHERE email=%s", (email,))
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if user and check_password_hash(user['password'], password):

            session['user_id'] = user['id']
            session['user_name'] = user['first_name']

            params = urllib.parse.urlencode({
                "user_id": user['id'],
                "name": user['first_name']
            })
            streamlit_url = "http://localhost:8501"
            return redirect(f"{streamlit_url}?{params}")

        flash("Invalid email or password!", "error")
        return redirect(url_for('login'))

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.clear()
    flash("Logged out successfully.", "success")
    return redirect(url_for('home'))


if __name__ == "__main__":
    app.run(debug=True)
