with open('main.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Find the line with if __name__
main_idx = None
for i, line in enumerate(lines):
    if 'if __name__ ==' in line:
        main_idx = i
        break

if main_idx:
    # Keep everything up to and including app.mainloop()
    with open('main.py', 'w', encoding='utf-8') as f:
        f.writelines(lines[:main_idx+2])
    print(f"Cleaned file. Kept {main_idx+2} lines.")
else:
    print("Could not find main block")
