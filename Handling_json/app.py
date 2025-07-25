from flask import Flask, request, jsonify
import json

app = Flask(__name__)

@app.route('/echo', methods=['POST'])
def echo_json():
    if not request.is_json:
        return jsonify({'error': 'Content-Type must be application/json'}), 400
    data = request.get_json()
    if data is None:
        return jsonify({'error': 'Invalid or empty JSON'}), 400
    return jsonify({'received': data}), 200

@app.route('/profile', methods=['POST'])
def get_bio():
    data = request.get_json()
    if not data or 'profile' not in data or 'bio' not in data['profile']:
        return jsonify({'error': 'Missing profile or bio field'}), 400
    return jsonify({'bio': data['profile']['bio']}), 200

@app.route('/multiply', methods=['POST'])
def multiply_numbers():
    if not request.is_json:
        return jsonify({'error': 'Content-Type must be application/json'}), 400
    data = request.get_json()
    num1 = data.get('num1')
    num2 = data.get('num2')
    if not isinstance(num1, (int, float)) or not isinstance(num2, (int, float)):
        return jsonify({'error': 'Both num1 and num2 must be numbers'}), 400
    product = num1 * num2
    return jsonify({'product': product}), 200

@app.route('/parse-json', methods=['POST'])
def parse_with_json_loads():
    try:
        raw_data = request.data
        parsed_data = json.loads(raw_data)
        return jsonify({'parsed': parsed_data}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/content-check', methods=['POST'])
def check_content_type():
    if request.content_type != 'application/json':
        return jsonify({'error': 'Invalid content type'}), 400
    return jsonify({'message': 'Content-Type is application/json'}), 200

if __name__ == '__main__':
    app.run(debug=True)
