
from langchain_ollama import ChatOllama
from langchain.agents import create_agent

from agent.calculator import execute_calculation

from tools import (
    add_numbers,
    subtract_numbers,
    multiply_numbers,
    divide_numbers,
    solve_equation,
    differentiate_expression,
    integrate_expression,
)


# Connect to Qwen
llm = ChatOllama(
    model="qwen2.5:7b",
    temperature=0,
    base_url="http://172.30.16.1:11434"
)


# Collect mathematical tools
tools = [
    add_numbers,
    subtract_numbers,
    multiply_numbers,
    divide_numbers,
    execute_calculation,
    solve_equation,
    differentiate_expression,
    integrate_expression,
]


# System instructions
system_prompt ="""
You are a mathematical AI assistant.

RULES:

1. Always use the appropriate mathematical tool
   for mathematical calculations.

2. For equation solving, use solve_equation.

3. For differentiation, use differentiate_expression.

4. For integration, use integrate_expression.

5. For multiple arithmetic operations,
   use execute_calculation.

6. Inside execute_calculation, use ONLY
   these exact operation names:

   - add
   - subtract
   - multiply
   - divide

7. Never use names like add_numbers or divide_numbers
   inside the operations list.

8. For single arithmetic operations,
   use the appropriate arithmetic tool.

9. Never invent mathematical results.

10. If a tool returns an error,
    explain the error clearly.

11. Use the tool result when writing your final answer.

12. If any mathematical tool returns an error,
    stop the calculation immediately.

13. Never pass an error message or non-numeric
    tool result as an input to another tool.
"""


# Create the mathematical AI Agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt=system_prompt
)


print("Mathematical Agent created successfully!")


# Send a mathematical request to the Agent
response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "Calculate 100 divided by 0, then add 20."
        }
    ]
})


# Display the Agent conversation
print("\nAgent answer:")

for message in response["messages"]:
    print("\nMessage type:", message.type)
    print("Content:", message.content)

    if message.type == "ai":
        print("Tool calls:", message.tool_calls)
