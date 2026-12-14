"""Entry for make.fun competition u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1: writes the entry text to /output/entry.txt."""
import os

TEXT = "I'm at 3%: you filmed a concert in 4K, doomscrolled through lunch, and left my charger at home like it pays rent there."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
