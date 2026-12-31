






import time
import requests

PLATFORMS = {
    "GitHub": "https://github.com/{}",
    "Reddit": "https://www.reddit.com/user/{}/",
    "GitLab": "https://gitlab.com/api/v4/users?username={}",
}

HEADERS = {
    "User-Agent": "OSINT-X/2.0"
}


def check_username(username):
    print("\n╭──────────────────────────────────────────────╮")
    print("│           USERNAME RESEARCH                  │")
    print("╰──────────────────────────────────────────────╯")
    print(f"\n[+] Target : {username}")
    print(f"[+] Sites  : {len(PLATFORMS)}")
    print()

    found = 0
    checked = 0

    for platform, url in PLATFORMS.items():
        target = url.format(username)
        checked += 1

        print(f"[*] Checking {platform}...", end=" ", flush=True)

        start = time.perf_counter()

        try:
            response = requests.get(
                target,
                timeout=5,
                headers=HEADERS,
                allow_redirects=True
            )

            elapsed = time.perf_counter() - start

            if platform == "GitLab":
                target = f"https://gitlab.com/{username}"

            if platform == "Reddit" and response.status_code == 200:
                print(f"UNVERIFIED  ({elapsed:.2f}s)")
                print(f"    check manually: {target}")

            elif platform == "GitLab" and response.status_code == 200 and not response.json():
                print(f"NOT FOUND  ({elapsed:.2f}s)")

            elif response.status_code == 200:
                print(f"FOUND  ({elapsed:.2f}s)")
                print(f"    └─ {target}")
                found += 1

            elif response.status_code == 404:
                print(f"NOT FOUND  ({elapsed:.2f}s)")

            else:
                print(f"HTTP {response.status_code}  ({elapsed:.2f}s)")

        except requests.RequestException as error:
            elapsed = time.perf_counter() - start
            print(f"FAILED  ({elapsed:.2f}s)")
            print(f"    └─ {error.__class__.__name__}")

    print("\n──────────────────────────────────────────────")
    print(f"[✓] Checked : {checked}")
    print(f"[+] Found   : {found}")
    print("──────────────────────────────────────────────")


if __name__ == "__main__":
    name = input("Username: ").strip()

    if name:
        check_username(name)
    else:
        print("[!] Username required.")
