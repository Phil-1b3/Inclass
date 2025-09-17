#!/usr/bin/env python3
"""
if-acl.py - IPv4 ACL Number Classification Script
A script that determines if an IPv4 ACL number is standard, extended, or neither.
"""

def main():
    """Main function that classifies IPv4 ACL numbers"""
    aclNum = int(input("What is the IPv4 ACL number? "))
    if aclNum >= 1 and aclNum <= 99:
        print("This is a standard IPv4 ACL.")
    elif aclNum >= 100 and aclNum <= 199:
        print("This is an extended IPv4 ACL.")
    else:
        print("This is not a standard or extended IPv4 ACL.")

if __name__ == "__main__":
    main()
