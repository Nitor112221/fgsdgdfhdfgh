import pathlib

from random_gen.generators import get_generator


def gen_sportloto_6_45(id_circulation):
    generator = get_generator()
    sequence = generator.get_n_from_k(6, 45)
    with pathlib.Path('sequence/{}.txt'.format(id_circulation)).open('w') as file:
        print(*sequence, file=file)


def gen_sportloto_7_49(id_circulation):
    generator = get_generator()
    sequence = generator.get_n_from_k(7, 49)
    with pathlib.Path('sequence/{}.txt'.format(id_circulation)).open('w') as file:
        print(*sequence, file=file)


def gen_sportloto_4_20(id_circulation):
    generator = get_generator()
    sequence = generator.get_n_from_k(4, 20)
    with pathlib.Path('sequence/{}.txt'.format(id_circulation)).open('w') as file:
        print(*sequence, file=file)


def gen_russian_loto(id_circulation):
    generator = get_generator()
    sequence = generator.get_permutation(90)
    with pathlib.Path('sequence/{}.txt'.format(id_circulation)).open('w') as file:
        print(*sequence, file=file)


def generate_circulation(id_circulation, type_circulation):
    if type_circulation == 'Спортлото «6 из 45»':
        gen_sportloto_6_45(id_circulation)
    elif type_circulation == 'Спортлото «7 из 49»':
        gen_sportloto_7_49(id_circulation)
    elif type_circulation == 'Спортлото «4 из 20»':
        gen_sportloto_4_20(id_circulation)
    elif type_circulation == '«Русское лото»':
        gen_russian_loto(id_circulation)
    