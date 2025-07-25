from flask import Flask, request
from flask_restful import Api, Resource

app = Flask(__name__)
api = Api(app)

users = []
user_id_counter = 1

def ApiResponse(success, message, data=None, status=200):
    response = {
        "success": success,
        "message": message,
    }
    if data is not None:
        response["data"] = data
    return response, status

class UserResource(Resource):
    def get(self, user_id):
        user = next((u for u in users if u['id'] == user_id), None)
        if user:
            return ApiResponse(True, "User found", user)
        return ApiResponse(False, "User not found", status=404)

    def put(self, user_id):
        user = next((u for u in users if u['id'] == user_id), None)
        if not user:
            return ApiResponse(False, "User not found", status=404)

        data = request.get_json()
        if not data:
            return ApiResponse(False, "Missing JSON data", status=400)

        if 'name' in data:
            user['name'] = data['name']
        if 'email' in data:
            if any(u['email'] == data['email'] and u['id'] != user_id for u in users):
                return ApiResponse(False, "Email already exists", status=400)
            user['email'] = data['email']

        return ApiResponse(True, "User updated", user)

    def delete(self, user_id):
        global users
        user = next((u for u in users if u['id'] == user_id), None)
        if not user:
            return ApiResponse(False, "User not found", status=404)
        users = [u for u in users if u['id'] != user_id]
        return ApiResponse(True, "User deleted")


class UserListResource(Resource):
    def get(self):
        return ApiResponse(True, "All users", users)

    def post(self):
        global user_id_counter
        data = request.get_json()
        if not data or 'name' not in data or 'email' not in data:
            return ApiResponse(False, "Missing 'name' or 'email'", status=400)

        if any(u['email'] == data['email'] for u in users):
            return ApiResponse(False, "Email already exists", status=400)

        new_user = {
            'id': user_id_counter,
            'name': data['name'],
            'email': data['email']
        }
        users.append(new_user)
        user_id_counter += 1
        return ApiResponse(True, "User created", new_user, status=201)


api.add_resource(UserListResource, '/api/users')
api.add_resource(UserResource, '/api/user/<int:user_id>')

if __name__ == '__main__':
    app.run(debug=True)
