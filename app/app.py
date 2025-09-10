from flask import Flask, jsonify, request

app = Flask(__name__)

# Nossa "base de dados" em memória. É apenas uma lista Python.
tasks = [
    {'id': 1, 'title': 'Comprar leite', 'done': False},
    {'id': 2, 'title': 'Aprender Docker', 'done': True}
]
next_id = 3

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify({'tasks': tasks})

@app.route('/tasks', methods=['POST'])
def create_task():
    global next_id
    if not request.json or not 'title' in request.json:
        return jsonify({'error': 'Título é obrigatório'}), 400

    new_task = {
        'id': next_id,
        'title': request.json['title'],
        'done': False
    }
    tasks.append(new_task)
    next_id += 1
    return jsonify({'task': new_task}), 201

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8000)