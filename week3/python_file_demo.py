with open("demo_file.txt", encoding= "utf-8-sig") as source:
    lines = source.readlines()

    print("line count:", len(lines))
    print("First line:", lines[0].strip)

    print("First 5 lines:")
    for line in lines[:5]:
        print(line.strip())

fairy_count=0
for line in lines:
    if "fairy" in line.lower():
        fairy_count += 1

summary = f"Number of lines containing 'fairy': {fairy_count}"
print(summary)

with open("summary.txt", "w", encoding="utf-8") as output:
    output.write(summary + "\n")