from app import app, db, bcrypt
from flask import request, render_template, redirect, url_for
from app.services import HabitService
from app.models import Habit, User
from flask_login import login_user, current_user, login_required, logout_user

service = HabitService()


# Home (Login Page)
@app.route('/')
def home():
    return render_template('login.html')


# Dashboard
@app.route('/dashboard')
@login_required
def dashboard():
    habits = current_user.habits

    habit_data = []
    for habit in habits:
        streak = service.get_streak(habit)
        habit_data.append({
            "habit": habit,
            "streak": streak
        })

    return render_template('dashboard.html', habit_data=habit_data)

# Register
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        if not username or not email or not password:
            return render_template('register.html', message="All fields required")

        if User.query.filter_by(email=email).first():
            return render_template('register.html', message="Email already exists")

        hashed = bcrypt.generate_password_hash(password).decode('utf-8')

        user = User(username=username, email=email, password_hash=hashed)
        db.session.add(user)
        db.session.commit()

        return redirect(url_for('home'))

    return render_template('register.html')


# Login
@app.route('/login', methods=['POST'])
def login():
    email = request.form.get('email')
    password = request.form.get('password')

    user = User.query.filter_by(email=email).first()

    if user and bcrypt.check_password_hash(user.password_hash, password):
        login_user(user)
        return redirect(url_for('dashboard'))

    return render_template('login.html', message="Invalid Credentials")


# Logout
@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('home'))


# Create Habit
@app.route('/create_habit', methods=['POST'])
@login_required
def create_habit():
    name = request.form.get('name')

    if not name:
        return redirect(url_for('dashboard'))

    service.create_habit(current_user, name)

    return redirect(url_for('dashboard'))


# Mark Habit Complete
@app.route('/mark_complete', methods=['POST'])
@login_required
def mark_complete():
    habit_id = request.form.get('habit_id')
    habit = Habit.query.get(habit_id)

    if not habit or habit.owner != current_user:
        return redirect(url_for('dashboard'))

    service.mark_complete(habit)

    return redirect(url_for('dashboard'))