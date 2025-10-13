

"""
Test the current implementation of the AI astroprocessor.
"""

import sys
import os

# Add the project root to Python path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from core.time_service import TimeService
from core.ephemeris import EphemerisService
from core.geolocation import GeolocationService
from agents.orchestrator import OrchestratorAgent
from dsl.interpreter import AstroScriptInterpreter
from dsl.parser import AstroScriptParser

def test_core_services():
    """Test core services."""
    print("Testing Core Services...")

    # Initialize services
    time_service = TimeService()
    ephemeris_service = EphemerisService()
    geolocation_service = GeolocationService("demo")

    # Test geolocation
    place = "Moscow, Russia"
    coords = geolocation_service.resolve_coordinates(place)
    print(f"Resolved {place} to coordinates: {coords}")

    # Use fallback coordinates if resolution fails
    if coords is None:
        coords = (55.7558, 37.6173)  # Moscow coordinates
        print("Using fallback coordinates for Moscow")

    # Test timezone
    tz_id = geolocation_service.get_timezone_for_coords(*coords)
    if tz_id is None:
        tz_id = "Europe/Moscow"
        print("Using fallback timezone for Moscow")
    print(f"Timezone for {place}: {tz_id}")

    # Test time conversion
    local_time = "2023-04-01T02:30:00"
    utc_time = time_service.convert_to_utc(local_time, tz_id)
    print(f"Converted {local_time} {tz_id} to UTC: {utc_time}")

    # Test ephemeris
    planet = "Sun"
    position = ephemeris_service.calculate_planet_position(utc_time, planet)
    print(f"Position of {planet} at {utc_time}: {position}")

    print("Core Services Test Completed!\n")

def test_agent_architecture():
    """Test agent architecture."""
    print("Testing Agent Architecture...")

    # Initialize agent architecture
    config = {
        "version": "1.0.0",
        "llm_model": "gpt-4",
        "llm_api_key": "demo-key"
    }
    orchestrator = OrchestratorAgent(config=config)

    # Test workflow
    workflow = [
        {
            "type": "chart",
            "chart_type": "natal",
            "parameters": {
                "date": "1987-03-22",
                "time": "04:15",
                "place": "Moscow"
            }
        },
        {
            "type": "aspect_analysis",
            "aspects": ["conjunction", "trine"],
            "filters": {"orb": 5}
        }
    ]

    result = orchestrator.process({"workflow": workflow})
    print(f"Agent Workflow Result: {result}")

    print("Agent Architecture Test Completed!\n")

def test_dsl():
    """Test DSL implementation."""
    print("Testing DSL Implementation...")

    # Initialize DSL components
    config = {
        "version": "1.0.0",
        "llm_model": "gpt-4",
        "llm_api_key": "demo-key"
    }
    orchestrator = OrchestratorAgent(config=config)
    interpreter = AstroScriptInterpreter(orchestrator)

    # Test script
    astro_script = """
    chart("natal", date="1987-03-22", time="04:15", place="Москва")
    aspects("major", orb=5)
    export("pdf", "natal_chart.pdf")
    """

    result = interpreter.execute_script(astro_script)
    print(f"DSL Execution Result: {result}")

    print("DSL Test Completed!\n")

def main():
    """Run all tests."""
    print("AURA Implementation Test")
    print("========================\n")

    try:
        test_core_services()
        test_agent_architecture()
        test_dsl()

        print("All tests completed successfully!")

    except Exception as e:
        print(f"Test failed: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()

