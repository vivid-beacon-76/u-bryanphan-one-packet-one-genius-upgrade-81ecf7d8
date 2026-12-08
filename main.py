import os

ENTRY = "Stir a spoonful of peanut butter and a squeeze of lime into the broth, and the noodles turn silky, nutty, and bright enough to pass for takeout."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
