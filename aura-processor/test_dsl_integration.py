


"""
Test DSL integration with agent architecture.
"""

import sys
import os
import json

# Add the project root to Python path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from dsl.astro_parser import parse
from dsl.interpreter import AstroScriptInterpreter
from agents.orchestrator import OrchestratorAgent

def test_dsl_parsing():
    """Test DSL parsing functionality."""
    print("Testing DSL Parsing...")

    # Test scripts
    scripts = {
        "natal": '''
        chart("natal", date="1987-03-22", time="04:15", place="Moscow");
        aspects("major", orb=5);
        export("pdf", "natal_chart.pdf");
        ''',

        "transit": '''
        chart("transit", base="natal", date="2025-11-03");
        aspects("conjunction", "square", orb=3);
        filter(planet="Mars" or planet="Saturn");
        export("json", "transit_data.json");
        ''',

        "progression": '''
        chart("progression", years=25);
        aspects("trine", "sextile");
        export("svg", "progression_graph.svg");
        ''',

        "solar_return": '''
        chart("solar_return", base="natal", date="2025-03-22");
        aspects("major", "minor");
        export("pdf", "solar_return.pdf");
        ''',

        "lunar_return": '''
        chart("lunar_return", base="natal", date="2025-04-15");
        aspects("conjunction", "trine");
        export("json", "lunar_return.json");
        ''',

        "progression_declaration": '''
        progression("secondary", years=25);
        aspects("trine", "sextile");
        export("svg", "progression_graph.svg");
        ''',

        "solar_return_declaration": '''
        solar_return(date="2025-03-22");
        aspects("major", "minor");
        export("pdf", "solar_return.pdf");
        ''',

        "lunar_return_declaration": '''
        lunar_return(date="2025-04-15");
        aspects("conjunction", "trine");
        export("json", "lunar_return.json");
        '''
    }

    # Parse and print AST
    for name, script in scripts.items():
        print(f"\n=== {name.upper()} SCRIPT ===")
        print(script)

        try:
            ast = parse(script)
            print(f"\n=== {name.upper()} AST ===")
            print(json.dumps(ast, indent=2, ensure_ascii=False))

        except Exception as e:
            print(f"Error parsing {name}: {str(e)}")

def test_dsl_execution():
    """Test DSL execution with agents."""
    print("\n\nTesting DSL Execution...")

    # Initialize agent architecture
    config = {
        "version": "1.0.0",
        "llm_model": "gpt-4",
        "llm_api_key": "demo-key"
    }
    orchestrator = OrchestratorAgent(config=config)
    interpreter = AstroScriptInterpreter(orchestrator)

    # Test scripts
    test_scripts = {
        "natal": '''
        chart("natal", date="1987-03-22", time="04:15", place="Moscow");
        aspects("major", orb=5);
        export("pdf", "natal_chart.pdf");
        ''',

        "progression": '''
        chart("progression", years=25);
        aspects("trine", "sextile");
        export("svg", "progression_graph.svg");
        ''',

        "solar_return": '''
        chart("solar_return", base="natal", date="2025-03-22");
        aspects("major", "minor");
        export("pdf", "solar_return.pdf");
        ''',

        "lunar_return": '''
        chart("lunar_return", base="natal", date="2025-04-15");
        aspects("conjunction", "trine");
        export("json", "lunar_return.json");
        ''',

        "progression_declaration": '''
        progression("secondary", years=25);
        aspects("trine", "sextile");
        export("svg", "progression_graph.svg");
        ''',

        "solar_return_declaration": '''
        solar_return(date="2025-03-22");
        aspects("major", "minor");
        export("pdf", "solar_return.pdf");
        ''',

        "lunar_return_declaration": '''
        lunar_return(date="2025-04-15");
        aspects("conjunction", "trine");
        export("json", "lunar_return.json");
        '''
    }

    # Execute each script
    for name, script in test_scripts.items():
        print(f"\nExecuting {name} script:")
        print(script)

        try:
            result = interpreter.execute_script(script)
            print(f"\n{name} execution result:")
            print(json.dumps(result, indent=2, ensure_ascii=False))

        except Exception as e:
            print(f"Error executing {name} script: {str(e)}")
            import traceback
            traceback.print_exc()

def main():
    """Run all tests."""
    print("AURA DSL Integration Test")
    print("========================\n")

    test_dsl_parsing()
    test_dsl_execution()

    print("\nAll tests completed!")

if __name__ == "__main__":
    main()


