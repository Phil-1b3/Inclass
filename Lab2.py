def main():
    print("Hello, World!")
    
    my_list = ["apple", "banana", "cherry", "date", "elderberry"]
    
    print(f"Data type of my_list: {type(my_list)}")
    
    print(f"Number of items in the list: {len(my_list)}")
    
    
    print(f"List content: {my_list}")
    
    ipAddress = {"R1": "10.1.1.1", "R2": "10.2.2.1", "R3": "10.3.3.1"}
    
    print(f"Data type of ipAddress: {type(ipAddress)}")
    
    print(f"Dictionary content: {ipAddress}")
    
    firstName = input("What is your first name? ")
    
    print("Hello " + firstName + "!")

if __name__ == "__main__":
    main()