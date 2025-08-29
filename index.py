def read_and_modify_file():
    # Prompt the user for the input filename
    filename = input("Enter the filename to read: ")

    try:
        # Open and read the input file
        with open(filename, 'r') as file:
            content = file.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Create the output filename
        output_filename = f"modified_{filename}"

        # Write the modified content to the new file
        with open(output_filename, 'w') as new_file:
            new_file.write(modified_content)

        print(
            f"Successfully created {output_filename} with the processed content.")

    except FileNotFoundError:
        print(
            f"Error: The file '{filename}' was not found. Please check the filename and try again.")
    except IOError:
        print(
            f"Error: The file '{filename}' could not be read or written. Check permissions and try again.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    read_and_modify_file()
