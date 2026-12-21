import ipaddress
import time
import sys
from ftplib import FTP, error_perm


def audit_ftp(host, wordlist):
    try:
        address = ipaddress.ip_address(host)

        if not address.is_private:
            print("Only private lab IPs are allowed.")
            return

        with open(wordlist, "r", encoding="utf-8") as file:
            credentials = [
                line.strip()
                for line in file
                if line.strip() and ":" in line
            ]

        if not credentials or len(credentials) > 5:
            print("Wordlist must contain between 1 and 5 entries.")
            return

        for index, item in enumerate(credentials, start=1):
            username, password = item.split(":", 1)

            ftp = FTP(timeout=5)

            try:
                ftp.connect(host, 21)
                ftp.login(username, password)

                print(
                    f"[+] Successful test login: "
                    f"{username} (password hidden)"
                )

                ftp.quit()
                return

            except error_perm:
                print(f"[-] Attempt {index}: rejected")

            finally:
                try:
                    ftp.close()
                except Exception:
                    pass

            time.sleep(1)

        print("No valid credentials found.")

    except (OSError, ValueError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 weak_password_audit.py IP WORDLIST")
        sys.exit(1)

    audit_ftp(sys.argv[1], sys.argv[2])
