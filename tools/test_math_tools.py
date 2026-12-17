from agent.calculator import execute_calculation
from tools import (
    solve_equation,
    differentiate_expression,
    integrate_expression,
    add_numbers,
    subtract_numbers,
    multiply_numbers,
    divide_numbers,
)


def test_solve_equation():
    result = solve_equation.invoke({
        "equation": "x**2 - 9 = 0"
    })

    assert result["solutions"] == ["-3", "3"]


def test_differentiate_expression():
    result = differentiate_expression.invoke({
        "expression": "x**3 + 2*x**2 + 5"
    })

    assert result["derivative"] == "3*x**2 + 4*x"


def test_integrate_expression():
    result = integrate_expression.invoke({
        "expression": "x**3 + 2*x"
    })

    assert result["integral"] == "x**4/4 + x**2"


def test_invalid_equation():
    result = solve_equation.invoke({
        "equation": "x**2 +"
    })

    assert "error" in result


def test_invalid_expression():
    result = differentiate_expression.invoke({
        "expression": "x***2"
    })

    assert "error" in result

def test_add_numbers():
    result = add_numbers.invoke({
        "inputs": "10, 20, 30"
    })

    assert result["result"] == 60


def test_subtract_numbers():
    result = subtract_numbers.invoke({
        "inputs": "100, 20, 10"
    })

    assert result["result"] == 70


def test_multiply_numbers():
    result = multiply_numbers.invoke({
        "inputs": "5, 4, 2"
    })

    assert result["result"] == 40


def test_divide_numbers():
    result = divide_numbers.invoke({
        "inputs": "100, 5, 2"
    })

    assert result["result"] == 10


def test_divide_by_zero():
    result = divide_numbers.invoke({
        "inputs": "100, 0"
    })

    assert result["result"] == "Cannot divide by zero"

def test_execute_calculation():
    result = execute_calculation.invoke({
        "operations": [
            {"tool": "divide", "numbers": [100, 5]},
            {"tool": "multiply", "numbers": [3]},
            {"tool": "subtract", "numbers": [10]},
        ]
    })

    assert result == 50.0


def test_unsupported_operation():
    result = execute_calculation.invoke({
        "operations": [
            {"tool": "square_root", "numbers": [16, 2]}
        ]
    })

    assert result == "Unsupported operation: square_root"


def test_execute_calculation_divide_by_zero():
    result = execute_calculation.invoke({
        "operations": [
            {"tool": "divide", "numbers": [100, 0]},
            {"tool": "add", "numbers": [20]},
        ]
    })

    assert result == "Cannot divide by zero"
def test_add_numbers_without_numbers():
    result = add_numbers.invoke({
        "inputs": "hello world"
    })

    assert result["result"] == "No numbers found"

def test_subtract_one_number():
    result = subtract_numbers.invoke({
        "inputs": "10"
    })

    assert result["result"] == "At least two numbers are required"


def test_multiply_one_number():
    result = multiply_numbers.invoke({
        "inputs": "10"
    })

    assert result["result"] == "At least two numbers are required"


def test_divide_one_number():
    result = divide_numbers.invoke({
        "inputs": "10"
    })

    assert result["result"] == "At least two numbers are required"

def test_empty_equation():
    result = solve_equation.invoke({
        "equation": ""
    })

    assert "error" in result


def test_empty_derivative_expression():
    result = differentiate_expression.invoke({
        "expression": ""
    })

    assert "error" in result


def test_empty_integral_expression():
    result = integrate_expression.invoke({
        "expression": ""
    })

    assert "error" in result

def test_invalid_integral_expression():
    result = integrate_expression.invoke({
        "expression": "x***2"
    })

    assert "error" in result


def test_equation_without_right_side():
    result = solve_equation.invoke({
        "equation": "x**2 ="
    })

    assert "error" in result


def test_equation_without_equal_sign():
    result = solve_equation.invoke({
        "equation": "x**2 - 9"
    })

    assert "error" in result        