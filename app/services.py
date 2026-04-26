from app import db
from app.models import User, Habit, HabitLog
from datetime import date #for the marking_of_completion 
from datetime import date, timedelta #for streak calculation

class HabitService:
    def create_habit(self, user, name):
       habit_add = Habit(name=name, user_id= user.id)
       db.session.add(habit_add)
       db.session.commit()
       
    def mark_complete(self, habit):
        today=date.today()
        #to check if a log already exists for this habit today
        existing_log= HabitLog.query.filter_by(
            habit_id= habit.id,
            date=today
        ).first()
        if existing_log:
            return "Already completed today"
        
        new_log= HabitLog(habit_id= habit.id, date=today)
        db.session.add(new_log)
        db.session.commit()
        
        return "Marked as complete"
        
    def get_streak(self, habit):
        logs = HabitLog.query.filter_by(
        habit_id=habit.id
        ).order_by(HabitLog.date.desc()).all()
    
        today = date.today()
        expected_date = today
        streak = 0

    # 🔥 Fix: handle case when today is not completed
        if logs and logs[0].date != today:
            expected_date = today - timedelta(days=1)

        for log in logs:
            if log.date == expected_date:
                streak += 1
                expected_date -= timedelta(days=1)
            else:
                break

        return streak