# file_read_write.py

# Step 1: Read from the input file
with open("input.txt", "r") as file:
    content = file.read()

# Step 2: Modify the content (Example: make everything uppercase)
modified_content = content.upper()

# Step 3: Write the modified content to a new file
with open("output.txt", "w") as file:
    file.write(modified_content)

print("✅ File has been read, modified, and saved as output.txt")