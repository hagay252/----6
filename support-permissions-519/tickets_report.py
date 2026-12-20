from pathlib import Path

import pandas as pd


def main():
    data_path = Path(__file__).parent / "raw" / "tickets.csv"
    tickets = pd.read_csv(data_path, parse_dates=["created_at", "resolved_at"])
    tickets["resolution_hours"] = (
        tickets["resolved_at"] - tickets["created_at"]
    ).dt.total_seconds() / 3600

    print(f"Total tickets: {len(tickets)}")
    print(f"Resolved tickets: {tickets['resolved_at'].notna().sum()}")
    print(f"Median resolution time (hours): {tickets['resolution_hours'].median():.1f}")
    print("\nTickets by priority:")
    print(
        tickets.groupby("priority")["ticket_id"]
        .count()
        .rename("ticket_count")
        .to_string()
    )


if __name__ == "__main__":
    main()
