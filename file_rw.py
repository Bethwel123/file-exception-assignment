def modify_content(text):
    """Example modification: convert text to uppercase."""
    return text.upper()

try:
    with open("input.txt", "r") as infile:
        content = infile.read()

    modified = modify_content(content)

    with open("output.txt", "w") as outfile:
        outfile.write(modified)

    print("✅ File processed successfully! Check output.txt.")

except FileNotFoundError:
    print("❌ input.txt not found. Please create the file and try again.")
except Exception as e:
    print(f"⚠️ An unexpected error occurred: {e}")
