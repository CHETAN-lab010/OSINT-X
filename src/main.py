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


















































"""
OSINT-X v2.0
Ethical OSINT Research Toolkit
Built by ChetanHex
"""

import os
import sys
import time
from datetime import datetime


# ─────────────────────────────────────────────
# Terminal helpers
# ─────────────────────────────────────────────

def clear():
    os.system("clear")


def pause():
    input("\nPress Enter to continue...")


def type_text(text, delay=0.01):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


# ─────────────────────────────────────────────
# Banner
# ─────────────────────────────────────────────

def banner():
    print("""
╔══════════════════════════════════════════════╗
║                                              ║
║        ██████  ███████ ██ ███    ██ ███████ ║
║       ██    ██ ██      ██ ████   ██ ██      ║
║       ██    ██ ███████ ██ ██ ██  ██ █████   ║
║       ██    ██      ██ ██ ██  ██ ██ ██      ║
║        ██████  ███████ ██ ██   ████ ███████ ║
║                                              ║
║              O S I N T - X                  ║
║                 v2.0                         ║
║                                              ║
║        C H E T A N H E X                    ║
╚══════════════════════════════════════════════╝
""")


# ─────────────────────────────────────────────
# Menu
# ─────────────────────────────────────────────

def show_menu():
    print("""
┌──────────────────────────────────────────────┐
│              AVAILABLE MODULES               │
├──────────────────────────────────────────────┤
│                                              │
│   [1]  Username Research                     │
│   [2]  Domain Research                       │
│   [3]  Information Organizer                 │
│   [4]  System Information                    │
│   [5]  About OSINT-X                         │
│                                              │
│   [0]  Exit                                  │
│                                              │
└──────────────────────────────────────────────┘
""")


# ─────────────────────────────────────────────
# Modules
# ─────────────────────────────────────────────

def username_research():
    print("\n╭─ Username Research")
    username = input("╰─ Enter username: ").strip()

    if not username:
        print("[!] Username cannot be empty.")
        return

    print(f"\n[+] Research target: {username}")
    print("[*] Preparing public-source research...")
    time.sleep(1)

    print("\n[✓] Module ready.")
    print("[i] This module is limited to lawful public-information research.")


def domain_research():
    print("\n╭─ Domain Research")
    domain = input("╰─ Enter domain: ").strip()

    if not domain:
        print("[!] Domain cannot be empty.")
        return

    print(f"\n[+] Target: {domain}")
    print("[*] Domain research module initialized...")
    time.sleep(1)

    print("[✓] Module ready.")
    print("[i] Only public and authorized information should be analyzed.")


def information_organizer():
    print("""
╭──────────────────────────────────────────────╮
│           INFORMATION ORGANIZER              │
╰──────────────────────────────────────────────╯

  [1] Create research note
  [2] Back
""")

    choice = input("OSINT-X / Organizer > ").strip()

    if choice == "1":
        note = input("\nEnter note: ").strip()

        if note:
            filename = "research_notes.txt"

            with open(filename, "a", encoding="utf-8") as file:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                file.write(f"[{timestamp}] {note}\n")

            print(f"\n[✓] Note saved to {filename}")
        else:
            print("\n[!] Empty note.")

    elif choice != "2":
        print("\n[!] Invalid option.")


def system_information():
    print("\n╭─ System Information")
    print(f"│ OS       : {sys.platform}")
    print(f"│ Python   : {sys.version.split()[0]}")
    print(f"│ Started  : {datetime.now():%Y-%m-%d %H:%M:%S}")
    print("╰────────────────────")


def about():
    print("""
╭──────────────────────────────────────────────╮
│                  OSINT-X                     │
╰──────────────────────────────────────────────╯

  Open-source intelligence research toolkit.

  Version : 2.0
  Author  : ChetanHex
  Platform: Termux / Python

  Purpose:
  • Ethical research
  • CTF learning
  • Security education
  • Public-information analysis

  Use responsibly and only with proper
  authorization where required.
""")


# ─────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────

def main():
    clear()
    banner()

    print(f"[+] Session started: {datetime.now():%Y-%m-%d %H:%M:%S}")

    while True:
        show_menu()

        choice = input("OSINT-X > ").strip()

        if choice == "1":
            username_research()
            pause()

        elif choice == "2":
            domain_research()
            pause()

        elif choice == "3":
            information_organizer()
            pause()

        elif choice == "4":
            system_information()
            pause()

        elif choice == "5":
            about()
            pause()

        elif choice == "0":
            print("\n[+] Closing OSINT-X...")
            time.sleep(0.5)
            print("[+] Goodbye, ChetanHex.")
            break

        else:
            print("\n[!] Invalid option.")
            time.sleep(0.5)


if __name__ == "__main__":
    main()
