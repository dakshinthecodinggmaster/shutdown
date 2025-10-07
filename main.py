def shutdown(command):
    """Simulates a shutdown based on user input."""
    command = command.lower()
    
    if command == "yes":
        return "Shutting down..."
    elif command == "no":
        return "Shutdown aborted."
    else:
        return "Invalid input. Please enter 'yes' or 'no'."