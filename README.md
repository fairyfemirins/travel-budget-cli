# Travel Budget CLI

**Find travel destinations within your budget and date range.**

![Demo](https://via.placeholder.com/600x400?text=Travel+Budget+CLI+Demo)

## Overview
A CLI tool to find travel destinations based on your budget and travel dates. Inspired by the [top post](https://www.reddit.com/r/SomebodyMakeThis/comments/bnp9f/a_travel_website_where_you_enter_the_date_and_the/) in `r/SomebodyMakeThis`.

## Features
- **Budget Filtering**: Enter your maximum budget to see all affordable destinations.
- **Date Range**: Specify departure and return dates.
- **Mock Data**: Test offline with built-in mock data.
- **Extensible**: Designed for easy integration with flight APIs (Skyscanner, Kiwi).

## Installation
```bash
# Clone the repository
git clone https://github.com/femirins/travel-budget-cli.git
cd travel-budget-cli

# Install dependencies (none for mock mode)
# pip install -r requirements.txt  # Uncomment for API mode
```

## Usage
```bash
# Basic usage (mock data)
python3 main.py --departure "NYC" --budget 500 --departure-date 2026-12-01 --return-date 2026-12-15 --mock

# Example output:
# Destination  | Price    | Airline      | Dates                 
# ---------------------------------------------------------------
# LAX          | $250     | Delta        | 2026-12-01 to 2026-12-15
# MIA          | $300     | American     | 2026-12-01 to 2026-12-15
```

## Technical Architecture
1. **Input Parsing**: Uses `argparse` for CLI arguments.
2. **Data Fetching**: Mock data for offline testing; extensible for API integration.
3. **Output Formatting**: Tabular output for readability.

## Roadmap
- [ ] Integrate Skyscanner/Kiwi API.
- [ ] Add currency conversion.
- [ ] Support one-way trips.

## License
MIT