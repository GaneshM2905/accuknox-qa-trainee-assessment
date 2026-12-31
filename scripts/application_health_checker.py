
import urllib.request
import urllib.error
from datetime import datetime


def check_application(url):
    print("\n===== APPLICATION HEALTH CHECK =====")
    print("Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("Checking:", url)

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "Application-Health-Checker"}
        )

        with urllib.request.urlopen(request, timeout=10) as response:
            status_code = response.status

            print("HTTP Status Code:", status_code)

            if 200 <= status_code < 300:
                print("Status: HEALTHY")
            elif 300 <= status_code < 400:
                print("Status: REDIRECT")
            else:
                print("Status: UNHEALTHY")

    except urllib.error.HTTPError as error:
        print("HTTP Status Code:", error.code)
        print("Status: UNHEALTHY")

    except urllib.error.URLError as error:
        print("Connection Error:", error.reason)
        print("Status: UNREACHABLE")

    except Exception as error:
        print("Error:", error)
        print("Status: UNREACHABLE")

    print("====================================")


if __name__ == "__main__":
    website = input("Enter application URL (e.g. https://example.com): ").strip()

    if not website.startswith(("http://", "https://")):
        website = "https://" + website

    check_application(website)
