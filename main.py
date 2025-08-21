
print('---------------------------------------------')
print("=== Welcome to the Read & Write Program ===")
print('---------------------------------------------')

def read_file(filename:str):
    """Read and print file content"""
    with open(filename, "r") as file:
        data = file.read()
    print(f"\n--- Content of {filename} ---")
    print(data)
    print("-----------------------------\n")
    return data

try:
    # ask user for filename
    filename = input("Enter filename: ")

    # read original file
    original_content = read_file(filename)

    # ask user for new input
    new_text = input(f"({filename}) - type something to modify or 'exit'> ")

    if new_text.lower() != "exit":
        # create a new version of the filename
        new_filename = filename + "_modified.txt"

        # write into new file
        with open(new_filename, "w") as file:
            file.write(original_content + "\n" + new_text)

        print(f"Saved a new version in '{new_filename}'")
        read_file(new_filename)
    else:
        print("Exit without modifying file.")

except FileNotFoundError:
    print("file not found!")
except OSError:
    print("file cannot be read.")
