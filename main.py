import os
import shutil

LINE = "Simmer chicken stock with garlic and sesame oil 10 minutes, stir in miso-soy tare, boil ramen noodles 2 minutes, top with jammy egg, corn and scallions, then grate frozen ginger over the bowl."


def main():
    os.makedirs("/output", exist_ok=True)
    for name in os.listdir("/output"):
        path = os.path.join("/output", name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
