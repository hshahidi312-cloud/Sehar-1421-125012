import zlib
import os
from datetime import datetime


class FileCompressionSystem:

    def __init__(self):
        self.history = []

    def compress_file(self):
        try:
            print("\n===== FILE COMPRESSION =====")

            input_file = input("Enter file path to compress: ")

            if not os.path.exists(input_file):
                print("Error: File does not exist!")
                return

            output_file = input(
                "Enter output compressed file name (e.g. data.z): ")

            with open(input_file, "rb") as file:
                data = file.read()

            compressed_data = zlib.compress(data, level=9)

            with open(output_file, "wb") as file:
                file.write(compressed_data)

            original_size = os.path.getsize(input_file)
            compressed_size = os.path.getsize(output_file)

            ratio = (compressed_size / original_size) * 100

            print("\nCompression Successful!")
            print("-" * 40)
            print(f"Original Size   : {original_size:,} bytes")
            print(f"Compressed Size : {compressed_size:,} bytes")
            print(f"Compression Ratio: {ratio:.2f}%")

            self.history.append(
                f"{datetime.now()} -> Compressed {input_file}")

        except Exception as e:
            print("Compression Error:", e)

    def decompress_file(self):
        try:
            print("\n===== FILE DECOMPRESSION =====")

            input_file = input("Enter compressed file name: ")

            if not os.path.exists(input_file):
                print("Error: File does not exist!")
                return

            output_file = input("Enter restored file name: ")

            with open(input_file, "rb") as file:
                compressed_data = file.read()

            decompressed_data = zlib.decompress(compressed_data)

            with open(output_file, "wb") as file:
                file.write(decompressed_data)

            print("\nDecompression Successful!")

            self.history.append(
                f"{datetime.now()} -> Decompressed {input_file}")

        except Exception as e:
            print("Decompression Error:", e)

    def file_information(self):
        try:
            print("\n===== FILE INFORMATION =====")

            file_name = input("Enter file name: ")

            if not os.path.exists(file_name):
                print("File not found!")
                return

            size = os.path.getsize(file_name)

            print("\nFile Details")
            print("-" * 40)
            print("File Name :", os.path.basename(file_name))
            print("File Size :", f"{size:,} bytes")
            print("Location  :", os.path.abspath(file_name))

        except Exception as e:
            print("Error:", e)

    def view_history(self):
        print("\n===== OPERATION HISTORY =====")

        if len(self.history) == 0:
            print("No operations performed yet.")
        else:
            for item in self.history:
                print(item)

    def display_menu(self):
        print("\n")
        print("=" * 60)
        print("        FILE COMPRESSION MANAGEMENT SYSTEM")
        print("=" * 60)
        print("1. Compress File")
        print("2. Decompress File")
        print("3. File Information")
        print("4. View History")
        print("5. Exit")
        print("=" * 60)

    def run(self):

        while True:

            self.display_menu()

            choice = input("Enter your choice: ")

            if choice == "1":
                self.compress_file()

            elif choice == "2":
                self.decompress_file()

            elif choice == "3":
                self.file_information()

            elif choice == "4":
                self.view_history()

            elif choice == "5":
                print("\nThank You For Using File Compression System!")
                break

            else:
                print("Invalid Choice! Please Try Again.")


if __name__ == "__main__":

    system = FileCompressionSystem()
    system.run()