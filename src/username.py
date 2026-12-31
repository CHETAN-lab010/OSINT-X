






import time
import requests

PLATFORMS = {
    "GitHub": "https://github.com/{}",
    "Reddit": "https://www.reddit.com/user/{}/",
    "GitLab": "https://gitlab.com/api/v4/users?username={}",
    "Instagram": "https://www.instagram.com/{}/",
    "X (Twitter)": "https://x.com/{}",
    "Telegram": "https://t.me/{}",
    "YouTube": "https://www.youtube.com/@{}",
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


def _whois_query(server, domain):
    import socket as sk
    sock = sk.socket(sk.AF_INET, sk.SOCK_STREAM)
    sock.settimeout(5)
    sock.connect((server, 43))
    sock.send((domain + "\r\n").encode())
    data = b""
    while True:
        chunk = sock.recv(4096)
        if not chunk:
            break
        data += chunk
    sock.close()
    return data.decode(errors="ignore")


def whois_lookup(domain):
    try:
        result = _whois_query("whois.iana.org", domain)
        print(result)

        refer = None
        for line in result.splitlines():
            if line.lower().startswith("refer:"):
                refer = line.split(":", 1)[1].strip()
                break

        if refer:
            print(f"\n--- Details from {refer} ---\n")
            print(_whois_query(refer, domain))
    except Exception as error:
        print(f"[!] WHOIS failed: {error.__class__.__name__}")


def email_format_check(email):
    import re as rx
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    if rx.match(pattern, email):
        print(f"[/] {email} is a valid email format.")
    else:
        print(f"[!] {email} is NOT a valid email format.")


def ip_info(ip):
    try:
        response = requests.get(f"https://ipapi.co/{ip}/json/", timeout=5, headers=HEADERS)
        data = response.json()
        if "error" in data:
            print(f"[!] {data.get('reason', 'Lookup failed')}")
            return
        print(f"[+] IP       : {data.get('ip')}")
        print(f"[+] City     : {data.get('city')}")
        print(f"[+] Region   : {data.get('region')}")
        print(f"[+] Country  : {data.get('country_name')}")
        print(f"[+] ISP      : {data.get('org')}")
    except requests.RequestException as error:
        print(f"[!] Request failed: {error.__class__.__name__}")


def hash_check(filepath, expected_hash):
    import hashlib
    algo = hashlib.sha256() if len(expected_hash) == 64 else hashlib.md5()
    try:
        with open(filepath, "rb") as file:
            for chunk in iter(lambda: file.read(8192), b""):
                algo.update(chunk)
        actual = algo.hexdigest()
        if actual.lower() == expected_hash.lower():
            print(f"[/] Match. Hash: {actual}")
        else:
            print(f"[!] No match.\n    Expected: {expected_hash}\n    Actual  : {actual}")
    except FileNotFoundError:
        print("[!] File not found.")
