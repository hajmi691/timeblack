#!/usr/bin/env python3
"""
Initialize TimeBlock with sample data
Run this script to populate the database with sample tasks, goals, habits, etc.
"""

from datetime import datetime, date, timedelta
from app import create_app
from app.extensions import db
from app.models import Task, Goal, Event, Habit, HabitLog, JournalEntry, Category


def create_sample_categories():
    """Create sample categories."""
    categories = [
        'Work',
        'Personal',
        'Health',
        'Learning',
        'Family',
        'Finance'
    ]
    
    for cat_name in categories:
        if not Category.query.filter_by(name=cat_name).first():
            category = Category(name=cat_name)
            db.session.add(category)
    
    db.session.commit()
    print("✓ Sample categories created")


def create_sample_tasks():
    """Create sample tasks."""
    work_cat = Category.query.filter_by(name='Work').first()
    personal_cat = Category.query.filter_by(name='Personal').first()
    health_cat = Category.query.filter_by(name='Health').first()
    
    tasks = [
        {
            'title': 'Complete project proposal',
            'description': 'Finish the Q1 project proposal document',
            'priority': 'high',
            'due_date': date.today() + timedelta(days=2),
            'category': work_cat,
            'done': False
        },
        {
            'title': 'Review team performance',
            'description': 'Conduct quarterly performance reviews',
            'priority': 'normal',
            'due_date': date.today() + timedelta(days=7),
            'category': work_cat,
            'done': False
        },
        {
            'title': 'Buy groceries',
            'description': 'Weekly grocery shopping',
            'priority': 'normal',
            'due_date': date.today(),
            'category': personal_cat,
            'done': False
        },
        {
            'title': 'Schedule dentist appointment',
            'description': 'Annual dental checkup',
            'priority': 'low',
            'due_date': date.today() + timedelta(days=14),
            'category': health_cat,
            'done': False
        },
        {
            'title': 'Organize home office',
            'description': 'Clean and organize workspace',
            'priority': 'low',
            'due_date': date.today() - timedelta(days=1),
            'category': personal_cat,
            'done': True
        }
    ]
    
    for task_data in tasks:
        if not Task.query.filter_by(title=task_data['title']).first():
            task = Task(
                title=task_data['title'],
                description=task_data['description'],
                priority=task_data['priority'],
                due_date=task_data['due_date'],
                category=task_data['category'],
                done=task_data['done']
            )
            db.session.add(task)
    
    db.session.commit()
    print("✓ Sample tasks created")


def create_sample_goals():
    """Create sample goals."""
    goals = [
        {
            'title': 'Learn Python Flask',
            'description': 'Master Flask web development framework',
            'start_date': date.today() - timedelta(days=30),
            'end_date': date.today() + timedelta(days=60),
            'progress': 65.0
        },
        {
            'title': 'Read 12 books this year',
            'description': 'Read one book per month',
            'start_date': date(date.today().year, 1, 1),
            'end_date': date(date.today().year, 12, 31),
            'progress': 25.0
        },
        {
            'title': 'Exercise regularly',
            'description': 'Work out 3 times per week',
            'start_date': date.today() - timedelta(days=14),
            'end_date': date.today() + timedelta(days=90),
            'progress': 40.0
        }
    ]
    
    for goal_data in goals:
        if not Goal.query.filter_by(title=goal_data['title']).first():
            goal = Goal(
                title=goal_data['title'],
                description=goal_data['description'],
                start_date=goal_data['start_date'],
                end_date=goal_data['end_date'],
                progress=goal_data['progress']
            )
            db.session.add(goal)
    
    db.session.commit()
    print("✓ Sample goals created")


def create_sample_events():
    """Create sample calendar events."""
    events = [
        {
            'title': 'Team Meeting',
            'start': datetime.combine(date.today() + timedelta(days=1), datetime.min.time().replace(hour=10)),
            'end': datetime.combine(date.today() + timedelta(days=1), datetime.min.time().replace(hour=11)),
            'all_day': False
        },
        {
            'title': 'Project Deadline',
            'start': datetime.combine(date.today() + timedelta(days=5), datetime.min.time()),
            'end': None,
            'all_day': True
        },
        {
            'title': 'Doctor Appointment',
            'start': datetime.combine(date.today() + timedelta(days=3), datetime.min.time().replace(hour=14, minute=30)),
            'end': datetime.combine(date.today() + timedelta(days=3), datetime.min.time().replace(hour=15, minute=30)),
            'all_day': False
        }
    ]
    
    for event_data in events:
        if not Event.query.filter_by(title=event_data['title']).first():
            event = Event(
                title=event_data['title'],
                start=event_data['start'],
                end=event_data['end'],
                all_day=event_data['all_day']
            )
            db.session.add(event)
    
    db.session.commit()
    print("✓ Sample events created")


def create_sample_habits():
    """Create sample habits."""
    habits = [
        {'name': 'Drink 8 glasses of water', 'target_per_day': 8},
        {'name': 'Exercise', 'target_per_day': 1},
        {'name': 'Read for 30 minutes', 'target_per_day': 1},
        {'name': 'Meditate', 'target_per_day': 1},
        {'name': 'Write in journal', 'target_per_day': 1}
    ]
    
    for habit_data in habits:
        if not Habit.query.filter_by(name=habit_data['name']).first():
            habit = Habit(
                name=habit_data['name'],
                target_per_day=habit_data['target_per_day']
            )
            db.session.add(habit)
    
    db.session.commit()
    
    # Create some habit logs for the past week
    habits = Habit.query.all()
    for i in range(7):
        log_date = date.today() - timedelta(days=i)
        for habit in habits:
            # Randomly log some habits
            import random
            if random.random() > 0.3:  # 70% chance of logging
                count = random.randint(1, habit.target_per_day)
                if not HabitLog.query.filter_by(habit_id=habit.id, date=log_date).first():
                    log = HabitLog(habit_id=habit.id, date=log_date, count=count)
                    db.session.add(log)
    
    db.session.commit()
    print("✓ Sample habits and logs created")


def create_sample_journal_entries():
    """Create sample journal entries."""
    entries = [
        {
            'content': 'Had a productive day at work today. Completed the first draft of the project proposal and got positive feedback from the team. Feeling motivated to continue with the next phase.',
            'mood': '😊 Happy',
            'created_at': datetime.now() - timedelta(days=1)
        },
        {
            'content': 'Went for a morning run today. The weather was perfect and I felt energized throughout the day. Need to make this a regular habit.',
            'mood': '😌 Calm',
            'created_at': datetime.now() - timedelta(days=3)
        },
        {
            'content': 'Spent quality time with family today. We had a great dinner together and played board games. These moments are precious.',
            'mood': '😊 Happy',
            'created_at': datetime.now() - timedelta(days=5)
        }
    ]
    
    for entry_data in entries:
        entry = JournalEntry(
            content=entry_data['content'],
            mood=entry_data['mood'],
            created_at=entry_data['created_at']
        )
        db.session.add(entry)
    
    db.session.commit()
    print("✓ Sample journal entries created")


def main():
    """Initialize the database with sample data."""
    print("Initializing TimeBlock with sample data...")
    print("=" * 50)
    
    app = create_app()
    
    with app.app_context():
        # Create all tables
        db.create_all()
        
        # Create sample data
        create_sample_categories()
        create_sample_tasks()
        create_sample_goals()
        create_sample_events()
        create_sample_habits()
        create_sample_journal_entries()
        
        print("=" * 50)
        print("✅ Sample data initialization completed!")
        print("\nYou can now run the application with:")
        print("  python run.py")
        print("\nOr for desktop mode:")
        print("  python desktop.py")


if __name__ == '__main__':
    main()