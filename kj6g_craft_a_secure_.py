Python
import os
import json
from flask import Flask, request, jsonify
from flask_jwt_extended import JWTManager, jwt_required, create_access_token

app = Flask(__name__)
app.config['SECRET_KEY'] = 'super-secret'
app.config['JWT_SECRET_KEY'] = 'jwt-super-secret'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = False

jwt = JWTManager(app)

# Simulator configuration
SIMULATOR_CONFIG = {
    'users': [
        {'username': 'admin', 'password': 'adminpwd', 'role': 'admin'},
        {'username': 'user', 'password': 'userpwd', 'role': 'user'}
    ],
    'endpoints': [
        {'path': '/api/public', 'method': 'GET', 'auth_required': False},
        {'path': '/api/private', 'method': 'GET', 'auth_required': True, 'role_required': 'admin'}
    ]
}

# In-memory database for simulation purposes
 DATABASE = {
    'users': SIMULATOR_CONFIG['users']
}

@app.route('/login', methods=['POST'])
def login():
    username = request.json.get('username')
    password = request.json.get('password')
    user = next((user for user in DATABASE['users'] if user['username'] == username and user['password'] == password), None)
    if user:
        access_token = create_access_token(identity=username)
        return jsonify(access_token=access_token), 200
    return jsonify({"msg": "Bad username or password"}), 401

@app.route('/api/private', methods=['GET'])
@jwt_required
def private_endpoint():
    return jsonify({'message': 'Hello, authenticated user!'}), 200

@app.route('/api/public', methods=['GET'])
def public_endpoint():
    return jsonify({'message': 'Hello, world!'}), 200

if __name__ == '__main__':
    app.run(debug=True)