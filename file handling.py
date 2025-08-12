def save_to_file(filename, text):
    
    try:
        with open(filename, "a") as file:  
            file.write(text + "\n")
        print("Data saved successfully!")
    except PermissionError:
        print("Error: You don't have permission to write to this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def read_file(filename):
    
    try:
        with open(filename, "r") as file:
            contents = file.read()
            if contents.strip() == "":
                print("The file is empty.")
            else:
                print("\nFile contents:")
                print(contents)
    except FileNotFoundError:
        print("Error: The file does not exist.")
    except PermissionError:
        print("Error: You don't have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


def main():
    filename = "data.txt"

    try:
        text = input("Enter text to save: ").strip()
        if text == "":
            raise ValueError("You must enter some text.")

        save_to_file(filename, text)
        read_file(filename)

    except ValueError as ve:
        print(f"Invalid input: {ve}")
    finally:
        print("Program finished.")


if __name__ == "__main__":
    main()
