

import flask
from flask import Flask, jsonify, request
import time
import random

app = Flask(__name__)

mock_user_profiles = {
    "1121": {"username": "alpha_dev", "fullName": "Alpha Developer", "followers": 1024},
    "1122": {"username": "beta_tester", "fullName": "Beta Tester", "followers": 256},
    "1123": {"username": "gamma_user", "fullName": "Gamma User", "followers": 512},
    "1124": {"username": "delta_pm", "fullName": "Delta Product Manager", "followers": 2048},
    "1125": {"username": "epsilon_ds", "fullName": "Epsilon Data Scientist", "followers": 4096},
}
valid_user_ids = list(mock_user_profiles.keys())

@app.route('/get_user_profile', methods=['GET'])
def get_user_profile():
    user_id_param = request.args.get('user_id')
    delay = random.uniform(0.1, 0.5)
    time.sleep(delay)
    if user_id_param:
        if user_id_param in mock_user_profiles:
            data = mock_user_profiles[user_id_param]
            data["user_id"] = user_id_param
            print(f"[SERVER] Sending profile for user_id {user_id_param}: {data} (after {delay:.2f}s delay)")
            return jsonify(data)
        else:
            error_msg = {"error": "user_not_found", "message": f"User with ID '{user_id_param}' does not exist."}
            print(f"[SERVER] User ID {user_id_param} not found (after {delay:.2f}s delay)")
            return jsonify(error_msg), 404
    else:
        error_msg = {"error": "bad_request", "message": "Parameter 'user_id' is required."}
        return jsonify(error_msg), 400

if __name__ == '__main__':
    print("Simple User Profile API Server running on http://127.0.0.1:5000")
    print("Endpoint: GET /get_user_profile?user_id=1121")
    app.run(debug=False, threaded=True, use_reloader=False)


.
