#!/usr/bin/env python3
"""
Water Reminder Application
Prompts users to drink water at specified time intervals.
"""

import time
import sys
from datetime import datetime


def get_interval():
    """Get the time interval from user input."""
    while True:
        try:
            interval = int(input("Enter the time interval in minutes: "))
            if interval > 0:
                return interval
            else:
                print("Please enter a positive number.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def display_water_reminder():
    """Display the water reminder message."""
    print("\n" + "=" * 50)
    print("💧 TIME TO DRINK WATER! 💧")
    print("=" * 50)
    print(f"Current Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("\nStay hydrated for better health!")
    print("Recommended: Drink at least 8 glasses of water per day.")
    print("=" * 50 + "\n")


def countdown(seconds):
    """Display a countdown timer."""
    print(f"\nNext reminder in {seconds // 60} minutes...")
    print("Press Ctrl+C to exit.\n")


def main():
    """Main function to run the water reminder application."""
    print("=" * 50)
    print("💧 WATER REMINDER APPLICATION 💧")
    print("=" * 50)
    print("\nThis application will remind you to drink water")
    print("at regular intervals to stay hydrated.\n")
    
    # Get interval from user
    interval_minutes = get_interval()
    interval_seconds = interval_minutes * 60
    
    print(f"\n✓ Reminder set for every {interval_minutes} minute(s)")
    print("Starting water reminder...\n")
    
    # Display first reminder immediately
    display_water_reminder()
    
    try:
        while True:
            # Countdown and wait
            countdown(interval_seconds)
            time.sleep(interval_seconds)
            
            # Display reminder
            display_water_reminder()
            
    except KeyboardInterrupt:
        print("\n\n" + "=" * 50)
        print("Water Reminder stopped by user.")
        print("Stay hydrated! Goodbye! 👋")
        print("=" * 50 + "\n")
        sys.exit(0)


if __name__ == "__main__":
    main()
