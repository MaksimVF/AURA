# AURA Astrological Processor

## Project Structure

```
aura-processor/
├── api/                  # API endpoints
├── core/                 # Business logic and core services
│   ├── time_service.py   # Time zone resolution & conversion
│   ├── ephemeris.py      # Astronomical calculations
│   └── geolocation.py    # Coordinate → timezone resolution
├── data/                 # Timezone and geolocation data
├── tests/                # Test cases
└── main.py               # Entry point
```

## Key Features

- Accurate timezone handling with IANA tzdb
- Swiss Ephemeris integration for astronomical calculations
- Geolocation-based timezone resolution
- Historical DST transition handling
- Version tracking for reproducibility

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   cd aura-processor
   pip install -r requirements.txt
   ```
3. Run the main script:
   ```bash
   python main.py
   ```

## Next Steps

1. Implement actual GeoNames integration
2. Add Swiss Ephemeris calculations
3. Create API endpoints
4. Add comprehensive test cases
