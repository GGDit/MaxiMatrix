from copy import deepcopy


class MatrixException(Exception):
    pass


class Matrix:
    __matrix: list = None
    __rows: int = None
    __cols: int = None

    def __init__(self, input_matrix: list):
        self.__matrix = input_matrix
        self.__rows = len(input_matrix)
        self.__cols = len(input_matrix[0])

    @property
    def rows(self):
        return self.__rows

    @property
    def columns(self):
        return self.__cols

    def __getitem__(self, index):
        if isinstance(index, tuple):
            # Если обращение matrix[i][j] преобразуется в matrix[(i, j)]
            row, col = index
            return self.__matrix[row][col]
        else:
            # Если обращение matrix[i] для получения строки
            return self.__matrix[index]

    def __setitem__(self, index, value):
        if isinstance(index, tuple):
            # Для случая matrix[i][j] = value
            row, col = index
            self.__matrix[row][col] = value
        else:
            # Для случая matrix[i] = [значения]
            self.__matrix[index] = value

    def __add__(self, term_matrix):
        # Переопределение функции сложения матриц
        output_matrix = deepcopy(self.__matrix)
        for i in range(len(self.__matrix)):
            for j in range(len(self.__matrix[i])):
                output_matrix[i][j] += term_matrix[i][j]
        return Matrix(output_matrix)

    def __sub__(self, sub_matrix):
        # Переопределение функции вычитание матриц
        output_matrix = deepcopy(self.__matrix)
        for i in range(len(self.__matrix)):
            for j in range(len(self.__matrix[i])):
                output_matrix[i][j] -= sub_matrix[i][j]
        return Matrix(output_matrix)
