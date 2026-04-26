from app import app, db
from app.models import User, Habit, HabitLog

with app.app_context():
    db.create_all()
    
    
if __name__ == "__main__":
    app.run(debug=True, port= 5001)