from models.matrix import Matrix
# TODO: Сделать List comprehension
m1 = Matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]])

m2 = Matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]])


m3 = m1 + m2
# TODO: Реализовать __repr__

for i in range(m3.rows):
    for j in range(m3.columns):
        print(m3[i][j], end=' ')
    print()

m4 = m1 - m2
print()

for i in range(m4.rows):
    for j in range(m4.columns):
        print(m4[i][j], end=' ')
    print()
# TODO: *Получить вместо "AttributeError" значение
print(m4._Matrix__cols)

# TODO: Объяснить Паше - консультанту с многолетним опытом, почему в петухоне
# нет инкапсуляции и как реализовать реальную инкапсуляцию
print(m4.__cols)
