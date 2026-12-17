
import re
from typing import List

import sympy as sp
from langchain_core.tools import tool


# ==============================
# Basic Mathematical Tools
# ==============================

@tool
def add_numbers(inputs: str) -> dict:
    """Extracts numbers from text and returns their sum."""

    numbers = [
        float(num)
        for num in re.findall(r"-?\d+(?:\.\d+)?", inputs)
    ]

    if not numbers:
        return {"result": "No numbers found"}

    return {"result": sum(numbers)}


@tool
def add_numbers_with_options(
    numbers: List[float],
    absolute: bool = False
) -> float:
    """Adds a list of numbers, optionally using absolute values."""

    if not numbers:
        raise ValueError("At least one number is required.")

    if absolute:
        numbers = [abs(number) for number in numbers]

    return sum(numbers)


@tool
def subtract_numbers(inputs: str) -> dict:
    """Extracts numbers from text and subtracts them sequentially."""

    numbers = [
        float(num)
        for num in re.findall(r"-?\d+(?:\.\d+)?", inputs)
    ]

    if not numbers:
        return {"result": "No numbers found"}

    if len(numbers) < 2:
        return {"result": "At least two numbers are required"}

    result = numbers[0]

    for number in numbers[1:]:
        result -= number

    return {"result": result}


@tool
def multiply_numbers(inputs: str) -> dict:
    """Extracts numbers from text and multiplies them."""

    numbers = [
        float(num)
        for num in re.findall(r"-?\d+(?:\.\d+)?", inputs)
    ]

    if not numbers:
        return {"result": "No numbers found"}

    if len(numbers) < 2:
        return {"result": "At least two numbers are required"}

    result = 1

    for number in numbers:
        result *= number

    return {"result": result}


@tool
def divide_numbers(inputs: str) -> dict:
    """Extracts numbers from text and divides them sequentially."""

    numbers = [
        float(num)
        for num in re.findall(r"-?\d+(?:\.\d+)?", inputs)
    ]

    if not numbers:
        return {"result": "No numbers found"}

    if len(numbers) < 2:
        return {"result": "At least two numbers are required"}

    if 0 in numbers[1:]:
        return {"result": "Cannot divide by zero"}

    result = numbers[0]

    for number in numbers[1:]:
        result /= number

    return {"result": result}


# ==============================
# SymPy Mathematical Tools
# ==============================

@tool
def solve_equation(equation: str) -> dict:
    """
    Solves a mathematical equation for x.
    Example: x**2 - 9 = 0
    """

    try:
        if not equation.strip():
            return {"error": "Equation cannot be empty."}

        if equation.count("=") != 1:
            return {
                "error": "Equation must contain exactly one equal sign."
            }

        left, right = equation.split("=")

        if not left.strip() or not right.strip():
            return {"error": "Both sides of the equation are required."}

        x = sp.Symbol("x")

        expression = sp.sympify(left) - sp.sympify(right)

        result = sp.solve(expression, x)

        return {
            "equation": equation,
            "solutions": [str(solution) for solution in result]
        }

    except (ValueError, TypeError, SyntaxError, sp.SympifyError):
        return {"error": "Invalid mathematical equation."}


@tool
def differentiate_expression(expression: str) -> dict:
    """
    Calculate the derivative of a mathematical expression with respect to x.
    Example: x**3 + 2*x**2 + 5
    """

    try:
        if not expression.strip():
            return {"error": "Expression cannot be empty."}

        x = sp.Symbol("x")
        expr = sp.sympify(expression)

        derivative = sp.diff(expr, x)

        return {
            "expression": expression,
            "derivative": str(derivative)
        }

    except (ValueError, TypeError, SyntaxError, sp.SympifyError):
        return {"error": "Invalid mathematical expression."}


@tool
def integrate_expression(expression: str) -> dict:
    """
    Calculate the indefinite integral of an expression with respect to x.
    Example: x**3 + 2*x
    """

    try:
        if not expression.strip():
            return {"error": "Expression cannot be empty."}

        x = sp.Symbol("x")
        expr = sp.sympify(expression)

        integral = sp.integrate(expr, x)

        return {
            "expression": expression,
            "integral": str(integral)
        }

    except (ValueError, TypeError, SyntaxError, sp.SympifyError):
        return {"error": "Invalid mathematical expression."}
