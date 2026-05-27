#!/usr/bin/env python3
"""
travel-budget-cli: Find travel destinations within a budget and date range.
Usage:
  python main.py --departure "NYC" --budget 500 --departure-date 2026-12-01 --return-date 2026-12-15
"""

import argparse
import json
import os
from datetime import datetime
from typing import List, Dict, Optional

# Mock data for offline testing
MOCK_DATA = [
    {
        "departure": "NYC",
        "destination": "LAX",
        "price": 250,
        "departure_date": "2026-12-01",
        "return_date": "2026-12-15",
        "airline": "Delta"
    },
    {
        "departure": "NYC",
        "destination": "MIA",
        "price": 300,
        "departure_date": "2026-12-01",
        "return_date": "2026-12-15",
        "airline": "American"
    },
    {
        "departure": "NYC",
        "destination": "LON",
        "price": 450,
        "departure_date": "2026-12-01",
        "return_date": "2026-12-15",
        "airline": "British Airways"
    }
]


def fetch_flights(
    departure: str,
    budget: float,
    departure_date: str,
    return_date: str,
    use_mock: bool = True
) -> List[Dict]:
    """Fetch flights from API or mock data."""
    if use_mock:
        return [
            flight for flight in MOCK_DATA 
            if flight["departure"] == departure 
            and flight["price"] <= budget
        ]
    else:
        # TODO: Integrate Skyscanner/Kiwi API
        raise NotImplementedError("API integration not implemented yet.")


def format_output(flights: List[Dict]) -> str:
    """Format flight results as a table."""
    if not flights:
        return "No destinations found within your budget."
    
    header = f"{'Destination':<12} | {'Price':<8} | {'Airline':<12} | {'Dates':<22}"
    separator = "-" * len(header)
    rows = [
        f"{flight['destination']:<12} | ${flight['price']:<7} | {flight['airline']:<12} | {flight['departure_date']} to {flight['return_date']}"
        for flight in flights
    ]
    return "\n".join([header, separator] + rows)


def main():
    parser = argparse.ArgumentParser(description="Find travel destinations within a budget.")
    parser.add_argument("--departure", required=True, help="Departure city (e.g., NYC)")
    parser.add_argument("--budget", type=float, required=True, help="Maximum budget for tickets")
    parser.add_argument("--departure-date", required=True, help="Departure date (YYYY-MM-DD)")
    parser.add_argument("--return-date", required=True, help="Return date (YYYY-MM-DD)")
    parser.add_argument("--mock", action="store_true", help="Use mock data for testing")
    args = parser.parse_args()
    
    try:
        datetime.strptime(args.departure_date, "%Y-%m-%d")
        datetime.strptime(args.return_date, "%Y-%m-%d")
    except ValueError:
        print("Error: Dates must be in YYYY-MM-DD format.")
        return
    
    flights = fetch_flights(
        departure=args.departure,
        budget=args.budget,
        departure_date=args.departure_date,
        return_date=args.return_date,
        use_mock=args.mock
    )
    print(format_output(flights))


if __name__ == "__main__":
    main()