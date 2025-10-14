

from astroscript_parser import parse_script
import json

def test_basic_commands():
    script = '''
    # Basic chart command
    chart(type="natal", date="1987-03-22", place="Moscow")

    # Filter with simple expression
    filter(expr=planet="Mars")

    # Export command
    export(format="pdf", target="chart.pdf")
    '''

    result = parse_script(script)
    print("Test 1 - Basic Commands:")
    print(result)
    print()

def test_logical_expressions():
    script = '''
    # Complex filter with logical expressions
    filter(expr=(planet="Mars" or planet="Saturn") and orb<=5)

    # Filter with nested expressions
    filter(expr=not(planet="Mars" and house=1))

    # Complex comparison
    filter(expr=orb>=3 and orb<=8)
    '''

    result = parse_script(script)
    print("Test 2 - Logical Expressions:")
    print(result)
    print()

def test_comments():
    script = '''
    # This is a comment
    chart(type="natal", date="1987-03-22", place="Moscow")  // Inline comment

    // Filter with comment
    filter(expr=planet="Mars")  # Another comment
    '''

    result = parse_script(script)
    print("Test 3 - Comments:")
    print(result)
    print()

def test_nested_calls():
    script = '''
    # Nested function calls
    aspects(base="natal", targets=filter(expr=planet="Mars"), orb=3)

    # Complex nested expressions
    chart(type="transit", date="2023-01-01", place=current_location())
    '''

    result = parse_script(script)
    print("Test 4 - Nested Calls:")
    print(result)
    print()

if __name__ == "__main__":
    test_basic_commands()
    test_logical_expressions()
    test_comments()
    test_nested_calls()

