from flask import Flask, request, jsonify

app = Flask(__name__)
users = []
user_id_counter = 1

@app.route('/api/users', methods=['GET'])
def get_users():
    return jsonify(users), 200

@app.route('/api/users', methods=['POST'])
def add_user():
    global user_id_counter
    data = request.get_json()

    if not data or 'name' not in data or 'email' not in data:
        return jsonify({'error': 'Missing name or email'}), 400

    if any(u['email'] == data['email'] for u in users):
        return jsonify({'error': 'Email already exists'}), 400

    user = {
        'id': user_id_counter,
        'name': data['name'],
        'email': data['email']
    }
    users.append(user)
    user_id_counter += 1
    return jsonify({'message': 'User added', 'user': user}), 201

@app.route('/api/users/<int:id>', methods=['GET'])
def get_user(id):
    user = next((u for u in users if u['id'] == id), None)
    if user:
        return jsonify(user), 200
    return jsonify({'error': 'User not found'}), 404

@app.route('/api/users/<int:id>', methods=['PUT'])
def update_user(id):
    data = request.get_json()
    if not data or 'name' not in data or 'email' not in data:
        return jsonify({'error': 'Missing name or email'}), 400

    existing = next((u for u in users if u['email'] == data['email'] and u['id'] != id), None)
    if existing:
        return jsonify({'error': 'Email already in use'}), 400

    for u in users:
        if u['id'] == id:
            u['name'] = data['name']
            u['email'] = data['email']
            return jsonify({'message': 'User updated', 'user': u}), 200

    return jsonify({'error': 'User not found'}), 404

@app.route('/api/users/<int:id>', methods=['DELETE'])
def delete_user(id):
    global users
    updated = [u for u in users if u['id'] != id]
    if len(updated) == len(users):
        return jsonify({'error': 'User not found'}), 404
    users = updated
    return jsonify({'message': 'User deleted'}), 200

@app.route('/api/users/clear', methods=['DELETE'])
def clear_users():
    global users, user_id_counter
    users = []
    user_id_counter = 1
    return jsonify({'message': 'All users cleared'}), 200

if __name__ == '__main__':
    app.run(debug=True)
