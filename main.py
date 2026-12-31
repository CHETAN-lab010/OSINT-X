import os
import sys
import time
import socket
import requests
from datetime import datetime

from src.username import check_username, whois_lookup, email_format_check, ip_info, hash_check


def clear():
    os.system("clear")


def pause():
    input("\nPress Enter to continue...")


def banner():
    print("==============================================")
    print("              O S I N T - X")
    print("                 v2.2")
    print("              C H E T A N H E X")
    print("==============================================")


def show_menu():
    print()
    print("[1] Username Research")
    print("[2] Domain Research")
    print("[3] Information Organizer")
    print("[4] System Information")
    print("[5] About OSINT-X")
    print("[6] WHOIS Lookup")
    print("[7] Email Format Check")
    print("[8] IP Info")
    print("[9] File Hash Check")
    print("[0] Exit")
    print()


def username_research():
    username = input("Enter username: ").strip()

    if not username:
        print("[!] Username cannot be empty.")
        return

    print("\n[*] Starting public profile research...")
    check_username(username)


def domain_research():
    domain = input("Enter domain: ").strip()

    if not domain:
        print("[!] Domain cannot be empty.")
        return

    domain = domain.replace("https://", "")
    domain = domain.replace("http://", "")
    domain = domain.split("/")[0]

    print("\n==============================================")
    print("              DOMAIN RESEARCH")
    print("==============================================")
    print("[+] Target:", domain)

    try:
        ip = socket.gethostbyname(domain)
        print("[+] IP Address:", ip)
    except (socket.gaierror, UnicodeError):
        print("[!] DNS lookup failed.")
        return

    url = "https://" + domain

    print("[*] Checking website...")

    try:
        response = requests.get(
            url,
            timeout=5,
            headers={"User-Agent": "OSINT-X/2.2"},
            allow_redirects=True
        )

        print("[+] HTTP Status:", response.status_code)
        print("[+] Final URL:", response.url)

        if response.status_code == 200:
            print("[✓] Website is reachable.")
        else:
            print("[i] Website responded with HTTP", response.status_code)

    except requests.RequestException as error:
        print("[!] Website request failed.")
        print("[i] Error:", error.__class__.__name__)

    print("==============================================")


def information_organizer():
    print("\nINFORMATION ORGANIZER")
    print("[1] Create research note")
    print("[2] Back")

    choice = input("OSINT-X / Organizer > ").strip()

    if choice == "1":
        note = input("Enter note: ").strip()

        if note:
            filename = "research_notes.txt"

            with open(filename, "a", encoding="utf-8") as file:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                file.write(f"[{timestamp}] {note}\n")

            print("[✓] Note saved to", filename)
        else:
            print("[!] Empty note.")

    elif choice == "2":
        return

    else:
        print("[!] Invalid option.")


def system_information():
    print("\nSYSTEM INFORMATION")
    print("----------------------------------------------")
    print("OS:", sys.platform)
    print("Python:", sys.version.split()[0])
    print("Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("----------------------------------------------")


def about():
    print("\nOSINT-X")
    print("----------------------------------------------")
    print("Version : 2.2")
    print("Author  : ChetanHex")
    print("Platform: Termux / Python")
    print()
    print("Purpose:")
    print("- Ethical OSINT research")
    print("- Security education")
    print("- CTF learning")
    print("- Public-information analysis")
    print()
    print("Use only with lawful authorization.")
    print("----------------------------------------------")


def main():
    clear()
    banner()

    print("[+] Session started:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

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

        elif choice == "6":
            domain = input("Enter domain: ").strip()
            if domain:
                whois_lookup(domain)
            pause()

        elif choice == "7":
            email = input("Enter email: ").strip()
            if email:
                email_format_check(email)
            pause()

        elif choice == "8":
            ip = input("Enter IP: ").strip()
            if ip:
                ip_info(ip)
            pause()

        elif choice == "9":
            path = input("Enter file path: ").strip()
            expected = input("Enter expected hash: ").strip()
            if path and expected:
                hash_check(path, expected)
            pause()

        elif choice == "0":
            print("\n[+] Closing OSINT-X...")
            time.sleep(0.5)
            print("[+] Goodbye, ChetanHex.")
            break

        else:
            print("[!] Invalid option.")
            time.sleep(0.5)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n[+] Goodbye.")
