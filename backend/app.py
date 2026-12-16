from dotenv import load_dotenv
from pymongo import MongoClient
from flask import Flask, request, render_template, redirect, url_for

load_dotenv()
import os

from pymongo import MongoClient
uri = os.getenv("MONGO_URI")
client = MongoClient(uri)

db=client.test

collection=db['git_assignment_to_do_list']

app = Flask(__name__, template_folder='../frontend/templates')


@app.route("/")
def index():
    return render_template("todo.html")

@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    try:
        todo_data = dict(request.form)
        collection.insert_one(todo_data)
        return redirect(url_for("index"))
    except Exception as e:
        return render_template("todo.html", error=str(e))

if __name__ == '__main__':
    app.run(debug=True)

