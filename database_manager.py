import pathlib
import threading
import sqlite3
import os
from datetime import datetime


class SingletonMeta(type):
    _instances = {}
    _lock = threading.Lock()

    def __call__(cls, *args, **kwargs):
        with cls._lock:
            if cls not in cls._instances:
                instance = super().__call__(*args, **kwargs)
                cls._instances[cls] = instance
            return cls._instances[cls]


class DatabaseManager(metaclass=SingletonMeta):
    def __init__(self, db_name="data/database.db"):
        if not hasattr(self, 'connection'):
            self.db_name = db_name
            self._connection = None
            self.cursor = None
            self._connect()

    def _connect(self):
        flag = False
        if not os.path.exists(self.db_name):
            flag = True

        if self._connection is None:
            self._connection = sqlite3.connect(self.db_name, check_same_thread=False)
            self.cursor = self._connection.cursor()

        if flag:
            self.create_tables()

    def create_tables(self):
        self.cursor.execute(
            """
            CREATE TABLE [circulation] (
                id   INTEGER PRIMARY KEY AUTOINCREMENT,
                type TEXT,
                time DATE
            );
            """
        )
        self._connection.commit()

    def get_all_circulation(self):
        data = self.cursor.execute("""SELECT * FROM circulation""").fetchall()
        new_data = []
        for i in data:
            with pathlib.Path('sequence/{}.txt'.format(i[0])).open('r') as file:
                data_x = file.read()
            data_x = list(map(int, data_x.split()))
            new_data.append([*i, data_x])

        return new_data


    def get_by_id(self, id_circulation):
        data = self.cursor.execute("""SELECT * FROM circulation WHERE id = ?""", (id_circulation, )).fetchone()
        if data:
            return data

        return None

    def create_circulation(self, type_circulation):
        create_time = datetime.now()
        self.cursor.execute("""INSERT INTO circulation (type, time) VALUES (?, ?)""", (type_circulation, create_time))
        self._connection.commit()
        id_circulation = self.cursor.execute("""SELECT id FROM circulation WHERE time = ?""", (create_time, )).fetchone()

        return id_circulation[0]

    def disconnect(self):
        if self._connection is not None:
            self._connection.close()
            self._connection = None
