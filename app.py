from flask import Flask, jsonify
from flask_cors import CORS
import requests
import sqlite3
import datetime

app = Flask(__name__)
CORS(app)

API_KEY = "b85fb2a1cc902466d206a4e5f1deddeb"

# 🌆 Major Indian Cities
CITIES = [
    "Delhi", "Mumbai", "Chennai", "Kolkata", "Bangalore", "Hyderabad", "Pune", "Ahmedabad",
    "Jaipur", "Lucknow", "Indore", "Bhopal", "Chandigarh", "Surat", "Nagpur", "Patna", 
    "Kanpur", "Vadodara", "Visakhapatnam", "Ludhiana", "Madurai", "Coimbatore", "Agra", 
    "Varanasi", "Meerut", "Ranchi", "Raipur", "Thiruvananthapuram", "Guwahati", "Jodhpur",
    "Amritsar", "Nashik", "Aurangabad", "Rajkot", "Srinagar", "Faridabad", "Ghaziabad", 
    "Noida", "Gwalior", "Vijayawada", "Mysuru", "Tiruchirappalli", "Dehradun", "Jabalpur",
    "Udaipur", "Hubballi", "Salem", "Warangal", "Bareilly", "Moradabad"
]

# 🗄 Initialize SQLite
def init_db():
    conn = sqlite3.connect("weather_data.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS weather (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    city TEXT,
                    temperature REAL,
                    humidity INTEGER,
                    pressure INTEGER,
                    wind_speed REAL,
                    description TEXT,
                    timestamp TEXT
                )''')
    conn.commit()
    conn.close()

init_db()

# 🧭 Fetch and store weather
@app.route("/fetch_weather", methods=["GET"])
def fetch_weather():
    conn = sqlite3.connect("weather_data.db")
    c = conn.cursor()
    c.execute("DELETE FROM weather")  # clear old data

    for city in CITIES:
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city},IN&appid={API_KEY}&units=metric"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            weather = (
                city,
                data["main"]["temp"],
                data["main"]["humidity"],
                data["main"]["pressure"],
                data["wind"]["speed"],
                data["weather"][0]["description"],
                datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            )
            c.execute(
                "INSERT INTO weather (city, temperature, humidity, pressure, wind_speed, description, timestamp) VALUES (?, ?, ?, ?, ?, ?, ?)",
                weather
            )

    conn.commit()
    conn.close()
    return jsonify({"message": "Weather data updated successfully!"})


# 🌤 Get weather data
@app.route("/get_weather", methods=["GET"])
def get_weather():
    conn = sqlite3.connect("weather_data.db")
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT * FROM weather")
    rows = c.fetchall()
    conn.close()
    return jsonify([dict(ix) for ix in rows])


if __name__ == "__main__":
    app.run(debug=True)
