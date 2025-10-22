import os.path

from flask import Flask, send_from_directory, render_template
import database_manager
from api import api

app = Flask(__name__)
app.register_blueprint(api)


@app.route('/download/<id_circulation>')
def download_file(id_circulation):
    return send_from_directory('sequence/', '{}.txt'.format(id_circulation), as_attachment=True)


@app.route('/')
def index():
    return render_template("index.html")


@app.route('/history')
def history():
    return render_template("h_index.html")


@app.route('/demo')
def demo():
    return render_template("demo.html")


if __name__ == '__main__':
    if not os.path.exists('data'):
        os.mkdir('data')
    if not os.path.exists('sequence'):
        os.mkdir('sequence')
    database_manager.DatabaseManager(db_name='data/db.sqlite3')
    app.run(port=8080)
