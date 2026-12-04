import pytest
from app import square, cube, fifth_power


# Square function
def square(n):
    return n**2


# Cube function
def cube(n):
    return n**3


# Fifth power function
def fifth_power(n):
    return n**5


# Test square
def test_square():
    assert square(2) == 4
    assert square(5) == 25
    assert square(3) == 9


# Test cube
def test_cube():
    assert cube(2) == 8
    assert cube(3) == 27
    assert cube(4) == 64


# Test fifth power
def test_fifth_power():
    assert fifth_power(2) == 32
    assert fifth_power(3) == 243
    assert fifth_power(4) == 1024


# Test zero
def test_zero():
    assert square(0) == 0
    assert cube(0) == 0
    assert fifth_power(0) == 0


# Test negative numbers
def test_negative_numbers():
    assert square(-2) == 4
    assert cube(-2) == -8
    assert fifth_power(-2) == -32


def test_invalid_input():
    with pytest.raises(TypeError):
        square("String")
