import os
import pathlib


class GeneratorBase:
    _file_path: str

    def get_num(self) -> int:
        os.system('{} > num.txt'.format(self._file_path))
        path_to_out_file = os.path.join(os.getcwd(), 'num.txt')
        with pathlib.Path(path_to_out_file).open('r') as file:
            num = int(file.read())

        return num

    def get_num_range(self, l, r):
        """generate number to l from r not inclusive"""
        num = self.get_num()
        num %= r - l
        num += l
        return num

    def get_sequence(self, n: int, l: int, r: int) -> list[int]:
        """generate sequence of length n of numbers to l from r not inclusive"""
        sequence = []
        for _ in range(n):
            sequence.append(self.get_num_range(l, r))

        return sequence

    def get_1_000_000(self):
        sequence = []
        while len(sequence) < 1_000_000:
            num = self.get_num()
            while num:
                if len(sequence) == 1_000_000:
                    break

                sequence.append(num & 1)
                num >>= 1

        return sequence

    def get_permutation(self, n):
        """generate permutation of length n"""
        permutation = []
        sequence = list(range(1, n + 1))
        for i in range(n, 0, -1):
            num = self.get_num_range(0, i)
            permutation.append(sequence[num])
            sequence.pop(num)

        return permutation

    def get_n_from_k(self, n, k):
        sample = []
        sequence = list(range(1, k + 1))
        for i in range(n):
            num = self.get_num_range(0, k - i)
            sample.append(sequence[num])
            sequence.pop(num)

        return sample


class GeneratorWindows(GeneratorBase):
    def __init__(self):
        self._file_path = os.path.join(os.getcwd(), 'random_gen\\windows_random.exe')
        super().__init__()


class GeneratorLinux(GeneratorBase):
    def __init__(self):
        self._file_path =  os.path.join(os.getcwd(), 'random_gen/linux_random')
        super().__init__()


def get_generator():
    if os.name == 'nt':
        generator = GeneratorWindows()
    else:
        generator = GeneratorLinux()

    return generator