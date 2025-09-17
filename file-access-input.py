#!/usr/bin/env python3
"""
file-access-input.py - Device Addition Script
A script that allows users to add new devices to the devices.txt file in append mode.
"""

def main():
    """Main function that allows user to add devices to devices.txt file"""
    file = open("devices.txt", "a")
    
    while True:
        newItem = input("Enter a new device name (or type 'exit' to quit): ")
        
        if newItem == "exit":
            print("All done!")
            break
        
        file.write(newItem + "\n")
        print(f"Added '{newItem}' to devices.txt")
    
    file.close()

if __name__ == "__main__":
    main()
