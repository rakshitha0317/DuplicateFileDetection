
import os
import hashlib
import argparse
from collections import defaultdict


def calculate_hash(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def find_duplicates(folder_path):
    hash_map = defaultdict(list)

    if not os.path.isdir(folder_path):
        raise ValueError("Folder does not exist: " + folder_path)

    for root, dirs, files in os.walk(folder_path):
        for filename in files:
            file_path = os.path.join(root, filename)

            try:
                file_hash = calculate_hash(file_path)
                hash_map[file_hash].append(file_path)
            except OSError as error:
                print(f"Could not read {file_path}: {error}")

    duplicates = {
        file_hash: paths
        for file_hash, paths in hash_map.items()
        if len(paths) > 1
    }

    return duplicates


def main():
    parser = argparse.ArgumentParser(
        description="Duplicate File Detection System"
    )

    parser.add_argument("folder", help="Folder to scan")

    args = parser.parse_args()

    try:
        duplicates = find_duplicates(args.folder)

        print("\n===== DUPLICATE FILE DETECTION =====")

        if duplicates:
            for number, paths in enumerate(duplicates.values(), 1):
                print(f"\nDuplicate Group {number}:")

                for path in paths:
                    print("  ", path)

            print("\nDuplicate groups found:", len(duplicates))

        else:
            print("\nNo duplicate files found.")

        print("\nScan completed successfully.")

    except ValueError as error:
        print(error)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
