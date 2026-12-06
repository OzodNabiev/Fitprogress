from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models import Workout, WorkoutSet, User
from schemas import WorkoutCreate, WorkoutResponse
from routers.auth import get_current_user

router = APIRouter(prefix="/workouts", tags=["Workouts"])

@router.post("/", response_model=WorkoutResponse)
def create_workout(workout: WorkoutCreate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    new_workout = Workout(
        user_id=current_user.id,
        date=workout.date,
        type=workout.type,
        notes=workout.notes,
        rpe=workout.rpe
    )
    db.add(new_workout)
    db.commit()
    db.refresh(new_workout)
    
    if workout.sets:
        for s in workout.sets:
            db_set = WorkoutSet(
                workout_id=new_workout.id,
                exercise_name=s.exercise_name,
                weight=s.weight,
                reps=s.reps,
                set_index=s.set_index
            )
            db.add(db_set)
        db.commit()
        db.refresh(new_workout)
    return new_workout

@router.get("/", response_model=list[WorkoutResponse])
def get_workouts(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    workouts = db.query(Workout).filter(Workout.user_id == current_user.id).all()
    return workouts