from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # allow cross-system access

# In-memory "database" for demo (replace with real DB later)
complaints = []
counter = 1


@app.route("/complaints", methods=["GET"])
def get_complaints():
    return jsonify(complaints)


@app.route("/complaints", methods=["POST"])
def add_complaint():
    global counter
    data = request.get_json()

    new_complaint = {
        "id": counter,
        "name": data.get("name"),
        "gender": data.get("gender"),
        "phone": data.get("phone"),
        "comment": data.get("comment"),
    }
    complaints.append(new_complaint)
    counter += 1
    return jsonify({"message": "Complaint added successfully", "complaint": new_complaint})


@app.route("/complaints/<int:complaint_id>", methods=["DELETE"])
def delete_complaint(complaint_id):
    global complaints
    complaints = [c for c in complaints if c["id"] != complaint_id]
    return jsonify({"message": f"Complaint {complaint_id} deleted"})


@app.route("/complaints/<int:complaint_id>", methods=["PUT"])
def update_complaint(complaint_id):
    data = request.get_json()
    for c in complaints:
        if c["id"] == complaint_id:
            c.update(data)
            return jsonify({"message": "Complaint updated", "complaint": c})
    return jsonify({"error": "Complaint not found"}), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
