import datetime
import os

class DuplicateVisitorError(Exception):
    pass

def main():
    filename = "visitors.txt"
    
    try:
        # Get visitor name
        name = input("Please enter the visitor's name: ").strip()
        if not name:
            print("Name cannot be empty.")
            return
        
        # Check last visitor and add new one
        try:
            with open(filename, 'r') as file:
                lines = file.readlines()
                if lines:
                    last_line = lines[-1].strip()
                    if ' - ' in last_line:
                        last_name = last_line.split(' - ')[0]
                        if last_name.lower() == name.lower():
                            raise DuplicateVisitorError(f"Visitor '{name}' already visited recently!")
        except FileNotFoundError:
            pass  # File doesn't exist yet
        
        # Add new visitor
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(filename, 'a') as file:
            file.write(f"{name} - {timestamp}\n")
        
        print(f"Visitor '{name}' added successfully at {timestamp}")
        
    except DuplicateVisitorError as e:
        print(f"Error: {e}")
    except KeyboardInterrupt:
        print("\nOperation cancelled by user.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()