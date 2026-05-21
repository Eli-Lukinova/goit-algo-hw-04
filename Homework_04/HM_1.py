from pathlib import Path
import shutil
import argparse


def copy_files(source_dir, destination_dir):

    try:

        for item in source_dir.iterdir():

            if item.is_dir():

                copy_files(item, destination_dir)

            elif item.is_file():

                extension = item.suffix.lower().replace(".", "")

                if extension == "":
                    extension = "no_extension"

                target_folder = destination_dir / extension

                target_folder.mkdir(parents=True, exist_ok=True)

                target_file = target_folder / item.name

                shutil.copy2(item, target_file)

                print(f"Скопійовано: {item.name}")

    except Exception as error:

        print(f"Помилка: {error}")


def main():

    parser = argparse.ArgumentParser(
        description="Сортування файлів за розширенням"
    )

    parser.add_argument(
        "source",
        nargs="?",
        default="source",
        help="Шлях до вихідної папки"
    )

    parser.add_argument(
        "--destination",
        default="dist",
        help="Шлях до папки призначення"
    )

    args = parser.parse_args()

    source_path = Path(args.source)
    destination_path = Path(args.destination)

    if not source_path.exists():

        print("Вихідна папка не існує")
        return

    destination_path.mkdir(parents=True, exist_ok=True)

    copy_files(source_path, destination_path)

    print("\nГотово")


if __name__ == "__main__":
    main()