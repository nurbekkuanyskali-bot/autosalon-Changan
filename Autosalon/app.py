from flask import Flask, render_template

app = Flask(__name__)

# ------------------ CARS ------------------
cars = [
    {
        "id": 1,
        "name": "Changan UNI-V",
        "price": 12000000,
        "image": "uni_v.jpg",
        "year": 2023,
        "engine": "1.5 Turbo",
        "power": "188 HP",
        "description": "Спорттық седан, жылдам және үнемді."
    },
    {
        "id": 2,
        "name": "Changan UNI-Z",
        "price": 13500000,
        "image": "uni_z.jpg",
        "year": 2024,
        "engine": "Hybrid 1.5",
        "power": "190 HP",
        "description": "Жаңа буын гибрид кроссовер."
    },
    {
        "id": 3,
        "name": "Changan Eado Plus",
        "price": 10500000,
        "image": "eado_plus.jpg",
        "year": 2022,
        "engine": "1.6",
        "power": "128 HP",
        "description": "Қалалық эконом седан."
    },
    {
        "id": 4,
        "name": "Changan CS75 Plus",
        "price": 14000000,
        "image": "cs75_plus.jpg",
        "year": 2023,
        "engine": "1.8 Turbo",
        "power": "233 HP",
        "description": "Мықты кроссовер, күшті двигатель."
    },
    {
        "id": 5,
        "name": "Changan UNI-K",
        "price": 16500000,
        "image": "uni_k.jpg",
        "year": 2024,
        "engine": "2.0 Turbo",
        "power": "226 HP",
        "description": "Премиум кроссовер."
    },
    {
        "id": 6,
        "name": "Changan UNI-T",
        "price": 15000000,
        "image": "uni_t.jpg",
        "year": 2023,
        "engine": "1.5 Turbo",
        "power": "177 HP",
        "description": "Жастарға арналған SUV."
    },
    {
        "id": 7,
        "name": "Changan CS55 Plus",
        "price": 13000000,
        "image": "cs55_plus.jpg",
        "year": 2022,
        "engine": "1.5 Turbo",
        "power": "181 HP",
        "description": "Ыңғайлы және үнемді."
    },
    {
        "id": 8,
        "name": "Changan Alsvin",
        "price": 9000000,
        "image": "alsvin.jpg",
        "year": 2021,
        "engine": "1.4",
        "power": "101 HP",
        "description": "Арзан седан."
    },
    {
        "id": 9,
        "name": "Changan Hunter Pickup",
        "price": 18000000,
        "image": "hunter.jpg",
        "year": 2023,
        "engine": "2.0 Diesel",
        "power": "163 HP",
        "description": "Жұмысқа арналған пикап."
    },
    {
        "id": 10,
        "name": "Changan CS35 Plus",
        "price": 11000000,
        "image": "cs35_plus.jpg",
        "year": 2022,
        "engine": "1.4 Turbo",
        "power": "160 HP",
        "description": "Қалаға ыңғайлы кроссовер."
    }
]

# ------------------ HOME ------------------
@app.route("/")
def home():
    return render_template("index.html", cars=cars)

# ------------------ CAR DETAIL ------------------
@app.route("/car/<int:car_id>")
def car_detail(car_id):
    car = next((c for c in cars if c["id"] == car_id), None)
    if not car:
        return "Car not found", 404
    return render_template("car.html", car=car)

# ------------------ CREDIT ------------------
@app.route("/credit")
def credit():
    return render_template("credit.html", cars=cars)

# ------------------ RUN ------------------
if __name__ == "__main__":
    app.run(debug=True)