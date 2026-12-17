
from typing import List
from typing_extensions import TypedDict

from langchain_core.tools import tool

from tools import (
    add_numbers,
    subtract_numbers,
    multiply_numbers,
    divide_numbers,
)


class Operation(TypedDict):
    tool: str
    numbers: List[float]


@tool
def execute_calculation(operations: List[Operation]):
    """
    Execute multiple mathematical operations sequentially.
    Each operation must contain a tool and numbers.
    """

    result = None

    if not operations:
        return "No operations provided."

    for operation in operations:
        tool_name = operation["tool"]
        numbers = operation["numbers"].copy()

        if result is not None:
            numbers.insert(0, result)

        if len(numbers) < 2:
            return f"Operation '{tool_name}' requires at least two numbers."

        inputs = ", ".join(str(number) for number in numbers)

        if tool_name == "add":
            operation_result = add_numbers.invoke({"inputs": inputs})

        elif tool_name == "subtract":
            operation_result = subtract_numbers.invoke({"inputs": inputs})

        elif tool_name == "multiply":
            operation_result = multiply_numbers.invoke({"inputs": inputs})

        elif tool_name == "divide":
            operation_result = divide_numbers.invoke({"inputs": inputs})

        else:
            return f"Unsupported operation: {tool_name}"

        result = operation_result["result"]

        # Stop execution if an operation fails
        if isinstance(result, str):
            return result

    return result
