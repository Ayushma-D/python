#Example 1: Weite all stringfs on one line.
lines = ["First line", "Second line", "Third line"]
with open("without_newlines.txt", "w", encoding="utf-8") as file:
 file.writelines(lines)

# Example 2: Write each string on its own line.​

lines = ["First line\n", "Second line\n", "Third line\n"]
with open("with_newlines.txt", "w", encoding="utf-8") as file:
 file.writelines(lines)