

"""
AURA Astrological Processor - Main Entry Point
"""

from core.time_service import TimeService
from core.ephemeris import EphemerisService
from core.geolocation import GeolocationService

def main():
    """Main function to demonstrate the services."""
    print("AURA Astrological Processor")
    print("===========================")

    # Initialize services
    time_service = TimeService()
    ephemeris_service = EphemerisService()

    # Replace with your actual GeoNames username
    GEONAMES_USERNAME = "demo"  # Use 'demo' for testing, but get your own for production
    geolocation_service = GeolocationService(GEONAMES_USERNAME)


    # Example workflow
    print("\nExample Workflow:")

    # 1. Resolve place to coordinates
    place = "Moscow, Russia"
    coords = geolocation_service.resolve_coordinates(place)

    if coords is None:
        print("Using fallback coordinates for Moscow")
        coords = (55.7558, 37.6173)  # Moscow coordinates

    print(f"Resolved {place} to coordinates: {coords}")

    # 2. Get timezone for coordinates
    tz_id = geolocation_service.get_timezone_for_coords(*coords)
    if tz_id is None:
        print("Using fallback timezone for Moscow")
        tz_id = "Europe/Moscow"

    print(f"Timezone for {place}: {tz_id}")

    # 3. Convert local time to UTC
    local_time = "2023-04-01T02:30:00"
    utc_time = time_service.convert_to_utc(local_time, tz_id)
    print(f"Converted {local_time} {tz_id} to UTC: {utc_time}")

    # 4. Calculate planet position
    planet = "Sun"
    position = ephemeris_service.calculate_planet_position(utc_time, planet)
    print(f"Position of {planet} at {utc_time}: {position}")

    # 5. Show versions
    print(f"\nUsing tzdb version: {time_service.get_tzdb_version()}")
    print(f"Using ephemeris version: {ephemeris_service.get_ephemeris_version()}")

if __name__ == "__main__":
    main()

