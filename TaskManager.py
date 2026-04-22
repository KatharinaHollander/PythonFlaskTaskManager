#!/bin/python3
from flask import Flask, jsonify, request
import json

app = Flask(__name__)

next_task_id = 3

tasks = [
    {"id": 1, "title": "buy milk", "done": False},
    {"id": 2, "title": "go to the gym", "done": True}
]

#BusinessLogic:
def task_is_valid(task):
    return "title" in task and isinstance(task.get("done"), bool)

def get_task_by_id(task_id):
    return next((t for t in tasks if t["id"] == task_id), None)


#Endpoints:

#CREATE:
@app.route("/tasks", methods=["POST"])
def add_task():
    global next_task_id
    data = request.get_json()
    
    if not task_is_valid(data):
        return jsonify({"error": "task data invalid"}), 400
    
    new_task = {
        "id": next_task_id,
        "title": data["title"],
        "done": data["done"]
    }
    
    tasks.append(new_task)
    next_task_id += 1
    return jsonify(new_task), 201, {"Location": f"/tasks/{new_task['id']}"}

#READ:
@app.route("/tasks", methods=["GET"])
def get_all_tasks():
    return jsonify(tasks)

@app.route("/tasks/<int:task_id>", methods=["GET"])
def get_single_task(task_id):
    task = get_task_by_id(task_id)
    if task is None:
        return jsonify({"error": "task not found"}), 404
    return jsonify(task)

#UPDATE:
@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    task = get_task_by_id(task_id)
    if task is None:
        return jsonify({"error": "task not found"}), 404
    
    data = request.get_json()
    
    task.update({
        "title": data.get("title", task["title"]),
        "done": data.get("done", task["done"])
    })
    
    return jsonify(task)

#DELETE:
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    task = get_task_by_id(task_id)
    if task is None:
        return "", 404
    
    tasks.remove(task)
    return "", 204

#main:
if __name__ == '__main__':
    app.run(debug=True, port=5000)