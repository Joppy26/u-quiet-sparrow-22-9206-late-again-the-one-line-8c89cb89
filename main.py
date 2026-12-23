import os

ENTRY = "Sorry I'm late, my GPS kept saying 'recalculating' so confidently I assumed it had found me a better life and was taking the scenic route."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
