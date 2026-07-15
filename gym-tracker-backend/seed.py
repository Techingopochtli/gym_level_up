from database import SessionLocal, engine, Base
from models.exercise import Exercise

Base.metadata.create_all(bind=engine)

EXERCISES = [
    # Pecho
    {"name": "Bench Press", "muscle_group": "chest", "description": "Barbell bench press", "default_sets": 4, "default_reps": 8},
    {"name": "Incline Dumbbell Press", "muscle_group": "chest", "description": "Incline dumbbell press", "default_sets": 3, "default_reps": 10},
    {"name": "Cable Flies", "muscle_group": "chest", "description": "Cable pec flies", "default_sets": 3, "default_reps": 12},

    # Espalda
    {"name": "Barbell Row", "muscle_group": "back", "description": "Barbell bent over row", "default_sets": 4, "default_reps": 6},
    {"name": "Pull-ups", "muscle_group": "back", "description": "Bodyweight pull-ups", "default_sets": 3, "default_reps": 8},
    {"name": "Lat Pulldown", "muscle_group": "back", "description": "Lat pulldown machine", "default_sets": 3, "default_reps": 10},

    # Hombros
    {"name": "Military Press", "muscle_group": "shoulders", "description": "Overhead military press", "default_sets": 3, "default_reps": 8},
    {"name": "Lateral Raises", "muscle_group": "shoulders", "description": "Dumbbell lateral raises", "default_sets": 3, "default_reps": 12},

    # Brazos
    {"name": "Barbell Curl", "muscle_group": "arms", "description": "Barbell bicep curl", "default_sets": 3, "default_reps": 10},
    {"name": "Tricep Dips", "muscle_group": "arms", "description": "Bodyweight tricep dips", "default_sets": 3, "default_reps": 8},

    # Piernas
    {"name": "Squat", "muscle_group": "legs", "description": "Barbell back squat", "default_sets": 4, "default_reps": 6},
    {"name": "Leg Press", "muscle_group": "legs", "description": "Machine leg press", "default_sets": 3, "default_reps": 10},
    {"name": "Leg Curl", "muscle_group": "legs", "description": "Machine leg curl", "default_sets": 3, "default_reps": 12},

    # Core
    {"name": "Plank", "muscle_group": "core", "description": "Bodyweight plank hold", "default_sets": 3, "default_reps": 60},
    {"name": "Ab Wheel", "muscle_group": "core", "description": "Ab wheel rollout", "default_sets": 3, "default_reps": 10},

    # Glúteos
    {"name": "Hip Thrusts", "muscle_group": "glutes", "description": "Barbell hip thrusts", "default_sets": 3, "default_reps": 10},
    {"name": "Bulgarian Split Squat", "muscle_group": "glutes", "description": "Bulgarian split squat", "default_sets": 3, "default_reps": 8},
]

def seed_exercises():
    db = SessionLocal()

    try:
        existing_count = db.query(Exercise).count()
        if existing_count > 0:
            print(f"✅ Base de datos ya contiene {existing_count} ejercicios. Saltando seed.")
            return

        for exercise_data in EXERCISES:
            exercise = Exercise(**exercise_data)
            db.add(exercise)

        db.commit()
        print(f"✅ Seed completado! {len(EXERCISES)} ejercicios agregados.")

    except Exception as e:
        db.rollback()
        print(f"❌ Error durante seed: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    seed_exercises()
