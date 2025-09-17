#!/usr/bin/env python3

def load_inventory(filename):
    """Load device inventory from file into a list of dictionaries"""
    devices = []
    try:
        with open(filename, 'r') as file:
            for line in file:
                line = line.strip()
                if line:  # Skip empty lines
                    parts = line.split(',')
                    if len(parts) == 5:
                        device = {
                            'name': parts[0],
                            'type': parts[1], 
                            'ip': parts[2],
                            'location': parts[3],
                            'model': parts[4]
                        }
                        devices.append(device)
    except FileNotFoundError:
        print(f"Error: {filename} not found!")
    return devices

def display_devices(devices):
    """Display all devices in a formatted table"""
    if not devices:
        print("No devices found!")
        return
    
    print("\n" + "="*80)
    print("NETWORK DEVICE INVENTORY")
    print("="*80)
    print(f"{'Name':<10} {'Type':<12} {'IP Address':<15} {'Location':<12} {'Model':<15}")
    print("-"*80)
    
    for device in devices:
        print(f"{device['name']:<10} {device['type']:<12} {device['ip']:<15} {device['location']:<12} {device['model']:<15}")
    
    print(f"\nTotal devices: {len(devices)}")

# Test the functions
if __name__ == "__main__":
    inventory = load_inventory("devices.txt")
    display_devices(inventory)
