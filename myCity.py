#!/usr/bin/env python3
"""
myCity.py - City Function Demo
A script that demonstrates defining and calling a function with arguments.
"""

def myCity(city):
    """Function that prints a statement about the city where you live"""
    print("I live in " + city + ".")

def main():
    """Main function that calls myCity with different city names"""
    myCity("Austin")
    myCity("Tokyo")
    myCity("Salzburg")

if __name__ == "__main__":
    main()