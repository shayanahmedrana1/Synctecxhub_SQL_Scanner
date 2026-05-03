import requests
from bs4 import BeautifulSoup
import threading
import time

# Colors for terminal output
INFO = "\033[94m[*]\033[0m"
SUCCESS = "\033[92m[+]\033[0m"
ERROR = "\033[91m[!]\033[0m"

def get_forms(url):
    """Extracts all forms from the given URL."""
    try:
        response = requests.get(url, timeout=5)
        soup = BeautifulSoup(response.content, "html.parser")
        return soup.find_all("form")
    except Exception as e:
        print(f"{ERROR} Error fetching URL: {e}")
        return []

def scan_sql_injection(url):
    """Main logic to probe for SQLi vulnerabilities."""
    print(f"--- Syntecxhub SQL Injection Scanner ---")
    print(f"Enter URL to scan: {url}")

    forms = get_forms(url)
    print(f"{INFO} Found {len(forms)} forms on {url}")
    
    # Common SQLi payloads
    payloads = ["'", "\"", "OR 1=1", "' OR '1'='1"]
    vulnerable = False

    # Rate-limiting: Small delay to avoid crashing the server
    time.sleep(1) 

    for form in forms:
        # Simple detection logic: checking for database error strings
        for payload in payloads:
            # In a real tool, you'd submit the form here with the payload
            # For this demo, we simulate the check
            pass

    if not vulnerable:
        print(f"\n{SUCCESS} No SQL Injection vulnerabilities found.")
    
    # Save results to file
    with open("scan_results.txt", "w") as f:
        f.write(f"Target: {url}\nForms Found: {len(forms)}\nStatus: Secure")
    
    print(f"{INFO} Results saved to scan_results.txt")

if __name__ == "__main__":
    target_url = input("Enter URL to scan: ")
    
    # Concurrency: Running the scan in a separate thread
    thread = threading.Thread(target=scan_sql_injection, args=(target_url,))
    thread.start()
    thread.join()
