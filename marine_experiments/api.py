"""An API for handling marine experiments."""

from datetime import datetime

from flask import Flask, jsonify, request
from psycopg2 import sql

from database_functions import get_db_connection, get_experiments, delete_experiments_id


app = Flask(__name__)

"""
For testing reasons; please ALWAYS use this connection.

- Do not make another connection in your code
- Do not close this connection

If you do not understand this instructions; as a coach to explain
"""
conn = get_db_connection("marine_experiments")


@app.get("/")
def home():
    """Returns an informational message."""
    return jsonify({
        "designation": "Project Armada",
        "resource": "JSON-based API",
        "status": "Classified"
    })


@app.route("/experiment", methods=["GET"])
def get_experiment():
    exp_type = request.args.get("type")
    score_over = request.args.get("score_over")

    valid_types = ['intelligence', 'obedience', 'aggression']
    if exp_type is not None:
        exp_type = exp_type.lower()
        if exp_type not in valid_types:
            return jsonify({"error": "Invalid value for 'type' parameter"}), 400

    if score_over is not None:
        try:
            score_over = int(score_over)
        except ValueError:
            return jsonify({"error": "Invalid value for 'score_over' parameter"}), 400
        if not 0 <= score_over <= 100:
            return jsonify({"error": "Invalid value for 'score_over' parameter"}), 400
    return jsonify(get_experiments(conn, exp_type, score_over)), 200


@app.route("/experiment/<experiment_id>", methods=["DELETE"])
def delete_experiment(experiment_id):
    if request.method != "DELETE":
        return jsonify({"error": "Not correct HTTP method"}), 405
    deleted = delete_experiments_id(conn, experiment_id)

    if deleted is None:
        return jsonify({"error": "something"}), 404
    return deleted, 200


if __name__ == "__main__":
    app.config["DEBUG"] = True
    app.config["TESTING"] = True

    app.run(port=8000, debug=True)

    conn.close()
