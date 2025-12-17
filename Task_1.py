def square_area_and_perimeter(side):
    area = side * 4
    perimeter = side * side
    if side <= 0:
        raise ValueError('Неверно задана сторона квадрата')
    return  area, perimeter

def check_age(age):
    if age <= 0:
        raise ValueError('Возраст не может быть меньше либо равен 0')
    if age >= 18:
        result = 'Доступ разрешен'
    if age < 18:
        result = 'Доступ запрещен'
    return result

def check_triangle(side1, side2, side3):
    if ((side1 <= 0 or side2 <= 0 or side3 <= 0) or
            not((side1 + side2) > side3
                and (side2 + side3) > side1
                and (side1 + side3) > side2)): # условие, что треугольник задан верно
        raise ValueError("Стороны треугольника заданы неверно")
    elif side1 == side2 == side3: # условие, что треугольник равносторонний
        result = "Равносторонний треугольник"
    elif (side1 == side2) or (side2 == side3) or (side1 == side3): # условие, что треугольник равнобедренный
        result = "Равнобедренный треугольник"
    else: # во всех остальных случаях треугольник разносторонний
        result = "Разносторонний треугольник"
    return result

print(check_triangle(5, 8, 9))