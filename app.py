from flask import Flask

app = Flask(__name__)

employees = [
    {
        "id": 1,
        "name": "Rahul",
        "city": "Bangalore",
        "department": "Engineering"
    },
    {
        "id": 2,
        "name": "Priya",
        "city": "Chennai",
        "department": "Human Resources"
    },
    {
        "id": 3,
        "name": "Arjun",
        "city": "Hyderabad",
        "department": "Finance"
    }
]


@app.get("/")
def home():
    return {
        "message": "Welcome to Employee Management API",
        "version": "1.0"
    }


@app.get("/employees")
def get_all_employees():
    return employees, 200


if __name__ == "__main__":
    app.run(debug=True)