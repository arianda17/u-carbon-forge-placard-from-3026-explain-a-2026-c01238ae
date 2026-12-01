import os

ENTRY = ("Acquired in 2026, this cordless stick vacuum lived on its wall dock "
         "between charges, whining for three minutes at a time as its owner "
         "pushed it across a rug until its red light pulsed, then tipped its "
         "cyclone of hair and crumbs into the bin before returning it to "
         "the dock.")

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
