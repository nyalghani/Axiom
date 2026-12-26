from ollama import chat
import sympy as sp
from pydantic import BaseModel
from typing import Literal

class MathRequest(BaseModel):
    operation: Literal[
        "Simplify", 
        "Factor", 
        "Expand", 
        "Differentiate", 
        "Integrate"]

def solve():
    eq = input("What's your equation?: ")
    prompt = input("What do you want to solve? ")

    response = chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": f"Identify the mathematical operation for {eq} based on {prompt}"
        }
    ],
    format=MathRequest.model_json_schema(),
    options={"temperature": 0}
)

    request = MathRequest.model_validate_json(response.message.content)


    x = sp.symbols("x")
    expression = sp.sympify(eq)

    if request is None:
        raise ValueError("Unsupported Operation")

    elif request.operation == "Simplify":
        return sp.simplify(expression)
    
    elif request.operation == "Factor":
        return sp.factor(expression)
    
    elif request.operation == "Expand":
        return sp.expand(expression)
    
    elif request.operation == "Differentiate":
        return sp.diff(expression, x)
    
    elif request.operation == "Integrate":
        return sp.integrate(expression, x)

    else:
        raise ValueError("Unsupported Operation")


print(solve())
