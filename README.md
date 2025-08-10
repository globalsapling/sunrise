# sunrise

Minimalist command line tool to check sunrise and sunset times.

## Usage

```bash
# Auto-detect location
sunrise

# Specific cities
sunrise --yvr        # Vancouver
sunrise --blr        # Bangalore  
sunrise --nyc        # New York
sunrise --sf         # San Francisco

# Custom coordinates
sunrise --lat 40.7128 --lng -74.0060

# Specific date
sunrise --date 2025-12-21
```

## Installation

1. Clone this repository
2. Install requirements: `pip install requests`
3. Add alias to your shell: `alias sunrise="python3 /path/to/sunrise.py 2>/dev/null"`

## Output

Simple one-line format: `☀️ 06:20 AM | 🌙 08:09 PM`

Uses sunrise-sunset.org API and ip-api.com for location detection.