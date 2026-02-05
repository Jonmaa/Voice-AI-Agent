from langchain.tools import tool
from sympy import sympify, N
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application


@tool
def calculator(expression: str) -> str:
    """
    Evaluates a mathematical expression and returns the result.
    Use it for any mathematical calculation: addition, subtraction,
    multiplication, division, exponents, etc.
    
    Args:
        expression: The mathematical expression to evaluate.
                   Examples: "2 + 2", "10 * 5", "2 ** 8", "100 / 4"
    
    Returns:
        The calculation result as a string.
    """
    try:
        # Using SymPy for SAFE expression evaluation (production-ready)
        # SymPy parses mathematical expressions without executing arbitrary code
        
        # Configure transformations for natural math notation
        transformations = standard_transformations + (implicit_multiplication_application,)
        
        # Parse and evaluate the expression safely
        parsed_expr = parse_expr(expression, transformations=transformations)
        
        # Evaluate to a numerical result
        result = float(N(parsed_expr))
        
        # Convert to int if it's a whole number, otherwise round to 2 decimals
        if result == int(result):
            result = int(result)
        else:
            result = round(result, 2)
        
        return f"The result of {expression} is: {result}"
        
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except Exception as e:
        return f"Error calculating: {str(e)}"


# TEST CODE
if __name__ == "__main__":
    print("=" * 50)
    print("CALCULATOR TEST")
    print("=" * 50)
    
    # Test some operations
    tests = [
        "2 + 2",
        "10 * 5",
        "100 / 4",
        "2 ** 10",  # 2 raised to 10
        "(5 + 3) * 2",
    ]
    
    for expr in tests:
        result = calculator.invoke(expr)
        print(f"  {expr} = {result}")
    
    print("\n✅ Test completed!")
