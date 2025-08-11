


"""
FastAPI Endpoints for AURA Astrological Processor
"""

from fastapi import APIRouter, HTTPException, Query
from typing import Optional
from datetime import datetime
from pydantic import BaseModel

from core.time_service import TimeService
from core.ephemeris import EphemerisService
from core.geolocation import GeolocationService

# Initialize services
time_service = TimeService()
ephemeris_service = EphemerisService()
geolocation_service = GeolocationService("demo")  # Replace with actual GeoNames username

router = APIRouter()

class CoordinatesResponse(BaseModel):
    latitude: float
    longitude: float

class TimezoneResponse(BaseModel):
    timezone_id: str

class PlanetPositionResponse(BaseModel):
    planet: str
    longitude: float
    latitude: float
    distance: float
    timestamp: datetime

@router.get("/resolve", response_model=CoordinatesResponse)
async def resolve_place(
    place_name: str = Query(..., description="Name of the place (e.g., 'Moscow, Russia')")
):
    """
    Resolve place name to coordinates.
    """
    coords = geolocation_service.resolve_coordinates(place_name)
    if coords is None:
        raise HTTPException(status_code=404, detail="Place not found")

    return CoordinatesResponse(latitude=coords[0], longitude=coords[1])

@router.get("/timezone", response_model=TimezoneResponse)
async def get_timezone(
    latitude: float = Query(..., description="Latitude"),
    longitude: float = Query(..., description="Longitude")
):
    """
    Get IANA timezone for given coordinates.
    """
    tz_id = geolocation_service.get_timezone_for_coords(latitude, longitude)
    if tz_id is None:
        raise HTTPException(status_code=404, detail="Timezone not found")

    return TimezoneResponse(timezone_id=tz_id)

@router.get("/convert", response_model=dict)
async def convert_time(
    local_time: str = Query(..., description="Local time in ISO format (e.g., '2023-04-01T02:30:00')"),
    timezone: str = Query(..., description="IANA timezone identifier (e.g., 'Europe/Moscow')")
):
    """
    Convert local time to UTC.
    """
    try:
        utc_time = time_service.convert_to_utc(local_time, timezone)
        return {"utc_time": utc_time.isoformat()}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/planet", response_model=PlanetPositionResponse)
async def get_planet_position(
    timestamp: str = Query(..., description="UTC timestamp in ISO format"),
    planet: str = Query(..., description="Planet name (e.g., 'Sun', 'Moon', 'Mars')")
):
    """
    Get planet position for given UTC timestamp.
    """
    try:
        utc_time = datetime.fromisoformat(timestamp)
        position = ephemeris_service.calculate_planet_position(utc_time, planet)

        return PlanetPositionResponse(
            planet=planet,
            longitude=position["longitude"],
            latitude=position["latitude"],
            distance=position["distance"],
            timestamp=utc_time
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/status", response_model=dict)
async def get_status():
    """
    Get service status and versions.
    """
    return {
        "time_service": {
            "tzdb_version": time_service.get_tzdb_version()
        },
        "ephemeris_service": {
            "version": ephemeris_service.get_ephemeris_version()
        },
        "geolocation_service": {
            "status": "active" if geolocation_service.geonames_username != "demo" else "demo_mode"
        }
    }

