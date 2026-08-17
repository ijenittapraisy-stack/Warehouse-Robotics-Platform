from flask import Flask, jsonify
from flask_cors import CORS
app = Flask(__name__)
CORS(app)

# Sample robot data
robots = [
    {"id": 1, "name": "Robot-01", "status": "Available"},
    {"id": 2, "name": "Robot-02", "status": "Busy"},
    {"id": 3, "name": "Robot-03", "status": "Charging"}
]
inventory = [
    {"id": 1, "item": "Laptop", "quantity": 25, "location": "A-01"},
    {"id": 2, "item": "Keyboard", "quantity": 40, "location": "A-02"},
    {"id": 3, "item": "Mouse", "quantity": 60, "location": "B-01"}
]
tasks = [
    {
        "id": 1,
        "task": "Pick Laptop",
        "robot": "Robot-01",
        "status": "Completed"
    },
    {
        "id": 2,
        "task": "Move Keyboard",
        "robot": "Robot-02",
        "status": "In Progress"
    },
    {
        "id": 3,
        "task": "Deliver Mouse",
        "robot": "Robot-03",
        "status": "Pending"
    }
]

# Home API
@app.route("/")
def home():
    return jsonify({
        "message": "Warehouse Robotics Backend is running!"
    })

# Robot status API
@app.route("/api/robots")
def get_robots():
    return jsonify(robots)

@app.route("/api/inventory")
def get_inventory():
    return jsonify(inventory)
@app.route("/api/tasks")
def get_tasks():
    return jsonify(tasks)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)