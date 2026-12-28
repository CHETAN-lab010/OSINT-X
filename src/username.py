import requests

PLATFORMS = {
    "GitHub": "https://github.com/{}",
    "Reddit": "https://www.reddit.com/user/{}/",
    "GitLab": "https://gitlab.com/{}",
}


def check_username(username):
    print(f"\n[*] Checking public profiles for: {username}\n")

    for platform, url in PLATFORMS.items():
        target = url.format(username)

        try:
            response = requests.get(
                target,
                timeout=5,
                headers={"User-Agent": "OSINT-X/1.0"}
            )

            if response.status_code == 200:
                print(f"[+] {platform}: FOUND")
                print(f"    {target}")

            elif response.status_code == 404:
                print(f"[-] {platform}: Not found")

            else:
                print(f"[?] {platform}: HTTP {response.status_code}")

        except requests.RequestException:
            print(f"[!] {platform}: Request failed")


if __name__ == "__main__":
    name = input("Username: ").strip()

    if name:
        check_username(name)
    else:
        print("[!] Username required.")
