#!/usr/bin/env python3
"""
myLocation.py - Location Class Demo
A script that demonstrates defining and using a class with __init__ method.
"""

class Location:
    def __init__(self, name, country):
        self.name = name
        self.country = country

    def myLocation(self):
        print("Hi, my name is " + self.name + " and I live in " + self.country + ".")

loc1 = Location("Tomas", "Portugal")
loc1.myLocation()

loc2 = Location("Ying", "China")
loc2.myLocation()

loc3 = Location("Amare", "Kenya")
loc3.myLocation()

your_loc = Location("Phil", "United States")
your_loc.myLocation()
