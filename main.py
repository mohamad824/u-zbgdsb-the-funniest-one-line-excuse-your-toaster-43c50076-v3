import os

ENTRY = "I read the sourdough's diary while it cooled by the sink and panicked at what it wrote about me, so I cremated the witness before you could slice it open."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
    print(len(ENTRY))