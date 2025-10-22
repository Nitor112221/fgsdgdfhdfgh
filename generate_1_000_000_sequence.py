import pathlib

from random_gen import generators

generator = generators.get_generator()

print('Началась генерация, это может занять некоторое время (зависит от вашего железа)')

sequence = generator.get_1_000_000()

with pathlib.Path('1_000_000.txt').open('w') as file:
    print(*sequence, file=file)

print('Генерация окончена, результат в файле 1_000_000.txt')