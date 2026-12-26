import os

TEXT = "Fry thick sourdough with 70g cheddar and gruyere, spread mayo outside, cook low 4 min per side flipping once, and swipe interior with Dijon mustard to cut fat."

def main():
    if not (1 <= len(TEXT) <= 200 and TEXT.strip()):
        raise ValueError("Invalid text length or content")
    
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dirs = {out_dir, "/output"}
    
    for d in dirs:
        try:
            os.makedirs(d, exist_ok=True)
            path = os.path.join(d, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(TEXT + "\n")
            print(f'{path}: {len(TEXT)} characters')
        except OSError:
            pass

if __name__ == "__main__":
    main()
