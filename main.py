from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import json
from pathlib import Path
import uvicorn

app = FastAPI() #Создаем приложение
DB_PATH = Path("database.json") #Путь к json-файлу


class Appointment(BaseModel):
    id: int #Уникальный идентификатор
    created_at: str  # дата записи
    appointment_date: str  # дата приёма
    client_id: int
    service_id: int


# Загрузка из файла
def load_data() -> List[dict]:
    if not DB_PATH.exists():
        return []
    with open(DB_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


# Сохранение в файл
def save_data(data: List[dict]):
    with open(DB_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


@app.get("/appointments", response_model=List[Appointment]) #Возвращает список всех записей
def get_appointments():
    return load_data()


@app.post("/appointments", response_model=Appointment) #Создаем новую запись и проверяем, чтобы ID был уникальным.
def create_appointment(appointment: Appointment):
    data = load_data()
    if any(item["id"] == appointment.id for item in data):
        raise HTTPException(status_code=400, detail="Appointment with this ID already exists")
    data.append(appointment.model_dump())
    save_data(data)
    return appointment


@app.get("/appointments/{appointment_id}", response_model=Appointment) #Возвращаем запись по ID или 404, если запись не найдена
def get_appointment(appointment_id: int):
    data = load_data()
    for item in data:
        if item["id"] == appointment_id:
            return item
    raise HTTPException(status_code=404, detail="Appointment not found")


@app.put("/appointments/{appointment_id}", response_model=Appointment) #Полностью обновляем запись по ID
def update_appointment(appointment_id: int, appointment: Appointment):
    data = load_data()
    for i, item in enumerate(data):
        if item["id"] == appointment_id:
            data[i] = appointment.dict()
            save_data(data)
            return appointment
    raise HTTPException(status_code=404, detail="Appointment not found")


@app.delete("/appointments/{appointment_id}") #Удаляем запись по ID
def delete_appointment(appointment_id: int):
    data = load_data()
    for i, item in enumerate(data):
        if item["id"] == appointment_id:
            data.pop(i)
            save_data(data)
            return {"message": "Appointment deleted"}
    raise HTTPException(status_code=404, detail="Appointment not found")

if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)