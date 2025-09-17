#!/usr/bin/env python3
"""
personal-info.py - Personal Information Collection Script
A script that collects personal information from the user and displays it in a formatted sentence.
"""

def main():
    """Main function that collects personal information and displays it"""
    first_name = input("What is your first name? ")
    last_name = input("What is your last name? ")
    location = input("What is your location? ")
    age = input("What is your age? ")
    
    print(f"Hi {first_name} {last_name}! Your location is {location} and you are {age} years old.")

if __name__ == "__main__":
    main()
