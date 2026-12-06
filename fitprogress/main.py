from fastapi import FastAPI
from database import engine
import models
from routers import auth, workouts

# Создаем таблицы в БД при запуске (если их нет)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="FitProgress API", version="0.1.0")

# Подключаем роутеры
app.include_router(auth.router, prefix="/api/v1")
app.include_router(workouts.router, prefix="/api/v1")

@app.get("/health")
def health():
    return {"status": "ok"}