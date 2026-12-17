import os

from flask import Flask, jsonify

app = Flask(__name__)
app.json.ensure_ascii = False

SERVICE_NAME = os.getenv("SERVICE_NAME", "kotbuz-api")
APP_ENV = os.getenv("APP_ENV", "local")
SHELTER_NAME = os.getenv("SHELTER_NAME", "Kotbuz")

# Учебные данные только для чтения. Возраст указан в годах.
DOGS = [
    {"id": 1, "name": "Бим", "age_years": 3, "breed": "Метис", "available": True},
    {"id": 2, "name": "Луна", "age_years": 2, "breed": "Хаски", "available": False},
    {"id": 3, "name": "Рэй", "age_years": 5, "breed": "Лабрадор", "available": True},
]


@app.get("/health")
def health():
    return jsonify(status="ok", service=SERVICE_NAME, env=APP_ENV)


@app.get("/dogs")
def dogs():
    return jsonify(shelter=SHELTER_NAME, dogs=DOGS)


@app.get("/dogs/<int:dog_id>")
def dog_details(dog_id):
    for dog in DOGS:
        if dog["id"] == dog_id:
            return jsonify(shelter=SHELTER_NAME, dog=dog)
    return jsonify(error="Собака не найдена"), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("APP_PORT", "8000")))
