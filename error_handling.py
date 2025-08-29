def read_file(filename):
    try:
        with open(filename, "r") as f:
            return f.read()
    except FileNotFoundError:
        print("❌ File not found. Please check the filename.")
    except PermissionError:
        print("❌ Permission denied. You can’t read this file.")
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")
    return None


# Main program
filename = input("Enter the filename to read: ")
data = read_file(filename)

if data:
    print("\n📄 File content:\n")
    print(data)