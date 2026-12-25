from openai import OpenAI
import sympy as sp
from pydantic import BaseModel
from typing import Literal
from sk import my_sk

client = OpenAI(api_key=my_sk)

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

    chat_completion = client.chat.completions.parse(
        model="gpt-6.2-sol",
        messages=[
            {
                "role": "user",
                "content": f"What operation must happen for {eq} to undergo {prompt}, result must be any of Simplify, Factor, Expand, Differentiate, Integrate"
            }
        ],
    response_format=MathRequest, max_tokens=5)

    request = chat_completion.choices[0].message.parsed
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
