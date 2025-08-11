

"""
Geolocation Service Module

Handles coordinate resolution and timezone lookup using GeoNames API.
"""

from typing import Optional, Tuple
import requests
from geopy.geocoders import GeoNames

class GeolocationService:
    def __init__(self, geonames_username: str):
        """
        Initialize the geolocation service.

        Args:
            geonames_username: GeoNames username for API access
        """
        self.geonames_username = geonames_username
        self.geolocator = GeoNames(username=geonames_username)

    def resolve_coordinates(
        self, place_name: str
    ) -> Optional[Tuple[float, float]]:
        """
        Resolve place name to coordinates using GeoNames.

        Args:
            place_name: Name of the place (e.g., 'Moscow, Russia')

        Returns:
            Tuple of (latitude, longitude) or None if not found
        """
        try:
            location = self.geolocator.geocode(place_name, exactly_one=True)
            if location:
                return (location.latitude, location.longitude)
            return None
        except Exception as e:
            print(f"Error resolving coordinates: {e}")
            return None

    def get_timezone_for_coords(
        self, lat: float, lon: float
    ) -> Optional[str]:
        """
        Get IANA timezone for given coordinates using GeoNames API.

        Args:
            lat: Latitude
            lon: Longitude

        Returns:
            IANA timezone identifier or None if not found
        """
        url = f"http://api.geonames.org/timezoneJSON?lat={lat}&lng={lon}&username={self.geonames_username}"

        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if 'timezoneId' in data:
                return data['timezoneId']
            return None
        except Exception as e:
            print(f"Error getting timezone: {e}")
            return None

