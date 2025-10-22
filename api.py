import os.path
import pathlib
import threading

import flask
from flask import Blueprint, jsonify, abort

import core
import database_manager

api = Blueprint('api', __name__)


@api.route('/get_all_circulation')
def get_all_circulation():
    data = database_manager.DatabaseManager().get_all_circulation()
    return jsonify(data), 200


@api.route('/get_circulation_by_id/<int:id_circulation>')
def get_circulation_by_id(id_circulation: int):
    data = database_manager.DatabaseManager().get_by_id(id_circulation)
    if data is None:
        return abort(404)

    return jsonify(data), 200


@api.route('/get_sequence_by_id/<int:id_circulation>')
def get_sequence_by_id(id_circulation):
    if not os.path.exists('sequence/{}.txt'.format(id_circulation)):
        return abort(404)

    with pathlib.Path('sequence/{}.txt'.format(id_circulation)).open('r') as file:
        data = file.read()

    data = list(map(int, data.split()))
    return jsonify(data), 200


@api.route('/create_circulation/<type_circulation>')
def create_circulation(type_circulation: str):
    if type_circulation not in ['Спортлото «6 из 45»', 'Спортлото «7 из 49»', 'Спортлото «4 из 20»', '«Русское лото»']:
        return abort(400)

    id_circulation = database_manager.DatabaseManager().create_circulation(type_circulation)
    threading.Thread(target=core.generate_circulation, args=(id_circulation, type_circulation)).start()
    return jsonify([id_circulation]), 200


@api.route('/check_exist_circulation/<int:id_circulation>')
def check_exist_circulation(id_circulation):
    result = database_manager.DatabaseManager().get_by_id(id_circulation)
    if result is None:
        return abort(404)

    # проверка на то, что последовательность сгенерирована
    if os.path.exists('sequence/{}.txt'.format(id_circulation)):
        return flask.Response(status=200)

    return flask.Response(status=202)
