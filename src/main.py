#!/usr/bin/env python3

"""
OSINT-X
Ethical OSINT research toolkit
Built by ChetanHex
"""

from datetime import datetime


def banner():
    print(r"""
   ____  _____ _____ _   _ _____  __  __
  / __ \|  __ \_   _| \ | |_   _| \ \/ /
 | |  | | |__) || | |  \| | | |    \  /
 | |  | |  ___/ | | | . ` | | |    /  \
 | |__| | |    _| |_| |\  |_| |_  / /\ \
  \____/|_|   |_____|_| \_|_____|/_/  \_\

        C H E T A N H E X
        OSINT-X v1.0
    """)


def show_menu():
    print("\n[+] Available Modules")
    print("  1. Username Research")
    print("  2. Domain Research")
    print("  3. Information Organizer")
    print("  4. About")
    print("  0. Exit")


def about():
    print("\nOSINT-X")
    print("Open-source intelligence toolkit")
    print("Purpose: ethical research, CTFs and security learning.")


def main():
    banner()

    print(f"[+] Started: {datetime.now():%Y-%m-%d %H:%M:%S}")

    while True:
        show_menu()
        choice = input("\nOSINT-X > ").strip()

        if choice == "1":
            print("\n[!] Username research module — coming soon.")

        elif choice == "2":
            print("\n[!] Domain research module — coming soon.")

        elif choice == "3":
            print("\n[!] Information organizer — coming soon.")

        elif choice == "4":
            about()

        elif choice == "0":
            print("\n[+] Goodbye, ChetanHex.")
            break

        else:
            print("\n[!] Invalid option.")


if __name__ == "__main__":
    main()
