import os.path

from flask import Flask

import database_manager
from api import api

app = Flask(__name__)
app.register_blueprint(api)

if __name__ == '__main__':
    if not os.path.exists('data'):
        os.mkdir('data')

    database_manager.DatabaseManager(db_name='data/db.sqlite3')
    app.run(port=8080)
