from flask import Flask, request, jsonify

app = Flask(__name__)

complaints = []

@app.route('/add', methods=['POST'])
def add_complaint():
    data = request.json
    complaints.append(data)
    return jsonify({"message": "Complaint added"})

@app.route('/all', methods=['GET'])
def get_complaints():
    return jsonify(complaints)

app.run(debug=True)
