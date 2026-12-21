import ipaddress
from ftplib import FTP


def anonymous_login(hostname):
    try:
        address = ipaddress.ip_address(hostname)

        if not address.is_private:
            print("Only private lab IPs are allowed.")
            return False

        with FTP(timeout=5) as ftp:
            ftp.connect(hostname, 21)
            ftp.login("anonymous", "lab@example.invalid")

            print(
                f"[+] {hostname}: "
                "FTP Anonymous Login Succeeded"
            )
            return True

    except Exception as error:
        print(f"[-] Anonymous Login Failed: {error}")
        return False


if __name__ == "__main__":
    host = input("Nhap IP FTP Server: ").strip()
    anonymous_login(host)
