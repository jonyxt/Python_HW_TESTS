import pytest

from Task_1 import square_area_and_perimeter, check_age, check_triangle


square_area_and_perimeter_params = ((4, 16, 16), (3.5, 14.0, 12.25))

@pytest.mark.parametrize(
    'side, exp_area, exp_perimeter',
    square_area_and_perimeter_params
)
def test_square_area_and_perimeter_with_params(side, exp_area, exp_perimeter):
    assert square_area_and_perimeter(side) == (exp_area, exp_perimeter)

def test_square_area_and_perimeter_wrong_side():
    with pytest.raises(ValueError):
        square_area_and_perimeter(-5)

def test_check_age_1():
    assert check_age(17) == 'Доступ запрещен'

def test_check_age_2():
    assert check_age(18) == 'Доступ разрешен'

def test_check_age_3():
    assert check_age(19) == 'Доступ разрешен'

def test_check_age_wrong_age():
    with pytest.raises(ValueError):
        check_age(0)

def test_check_triangle_1():
    assert check_triangle(5, 8, 9) == "Разносторонний треугольник"

def test_check_triangle_2():
    assert check_triangle(15, 15, 3) == "Равнобедренный треугольник"

def test_check_triangle_3():
    assert check_triangle(13, 13, 13) == "Равносторонний треугольник"

def test_check_triangle_wrong_side_1():
    with pytest.raises(ValueError):
        check_triangle(-5, 8, 13)

def test_check_triangle_wrong_side_2():
    with pytest.raises(ValueError):
        check_triangle(0, 1, 2)