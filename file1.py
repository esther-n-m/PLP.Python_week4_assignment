def modify_content(content):
    # Example modification: convert text to uppercase
    return content.upper()

def file_read_write():
    try:
        # Ask for filename
        filename = input("Enter the name of the file to read: ")

        # Read the content
        with open(filename, "r") as file:
            content = file.read()

        # Modify content
        modified_content = modify_content(content)

        # Write modified content to a new file
        new_filename = "modified_" + filename
        with open(new_filename, "w") as file:
            file.write(modified_content)

        print(f"Modified content written to {new_filename}")

    except FileNotFoundError:
        print("Error: The file does not exist.")
    except PermissionError:
        print("Error: You do not have permission to read/write this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the program
file_read_write()
