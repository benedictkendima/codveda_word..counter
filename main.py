filename = input("Enter file name: ")
try:
    with open(filename + ".txt", "r") as file :
        content = file.read()

        words = content.split()
        count = len(words)

        print(f"Number of words in the file: {count}")
except FileNotFoundError:
    print("File not found. Please check the file name and try again.")
except Exception as e:
    print(f"An error occurred: {e}")