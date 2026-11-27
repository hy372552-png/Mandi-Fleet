from flask import Flask, jsonify

app = Flask(__name__)

# Sample mandi data
mandi_rates = [
    {"mandi": "Azadpur", "crop": "Wheat", "price": 2400},
    {"mandi": "Najafgarh", "crop": "Rice", "price": 3100},
    {"mandi": "Ghaziabad", "crop": "Mustard", "price": 5500}
]

@app.route('/')
def home():
    return "<h1>Mandi-Fleet 🚜</h1><p>Kisan Transport Tracker Live</p><a href='/api/rates'>View Rates</a>"

@app.route('/api/rates')
def rates():
    return jsonify(mandi_rates)

@app.route('/api/fleet')
def fleet():
    return jsonify({"trucks": 5, "active": 3, "location": "Delhi to Mandi"})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
