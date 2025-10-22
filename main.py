import os.path

from flask import Flask, send_from_directory

import database_manager
from api import api

app = Flask(__name__)
app.register_blueprint(api)


@app.route('/download/<id_circulation>')
def download_file(id_circulation):
    return send_from_directory('sequence/', '{}.txt'.format(id_circulation), as_attachment=True)


if __name__ == '__main__':
    if not os.path.exists('data'):
        os.mkdir('data')
    if not os.path.exists('sequence'):
        os.mkdir('sequence')
    database_manager.DatabaseManager(db_name='data/db.sqlite3')
    app.run(port=8080)
