names = ["Ana", "Ben", "Chen"]
for name in names:
    print(f"Hi{name}!")
    
    with open("demo_file.txt", encoding="utf-8-sig") as source:
        lines = source.readlines()
        print("line count:", len(lines))
        print("first line:", lines[0])
        
        
        group_a = {"Ana", "Ben"}
        group_b = {"Ben", "chen"}
        print(group_a.intersection(group_b))
        