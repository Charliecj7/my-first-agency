import requests
from bs4 import BeautifulSoup

def audit_website(url):
    report_lines = []
    report_lines.append(f"--- SEO & Security Audit for: {url} ---")
    
    try:
        response = requests.get(url, timeout=10)
        status = "✅ Online" if response.status_code == 200 else f"❌ Error {response.status_code}"
        report_lines.append(f"Site Status: {status}")

        soup = BeautifulSoup(response.text, 'html.parser')

        # Check Title
        title = soup.title.string if soup.title else "MISSING"
        report_lines.append(f"Page Title: {title}")

        # Check Meta Description
        meta_desc = soup.find('meta', attrs={'name': 'description'})
        if meta_desc:
            report_lines.append("✅ Meta Description: Found")
        else:
            report_lines.append("❌ Meta Description: MISSING (Hurts Google Ranking)")

        # Check H1 Header
        h1 = soup.find('h1')
        if h1:
            report_lines.append(f"✅ H1 Header: Found ({h1.text.strip()})")
        else:
            report_lines.append("❌ H1 Header: MISSING (Bad for Readability)")

        # Check Security
        if url.startswith("https"):
            report_lines.append("✅ Security: Secure (HTTPS)")
        else:
            report_lines.append("⚠️ Security: NOT SECURE (Customers will see a warning)")

    except Exception as e:
        report_lines.append(f"❌ Error during audit: {e}")

    # SAVE TO FILE
    with open("audit_report.txt", "w", encoding="utf-8") as file:
        for line in report_lines:
            file.write(line + "\n")
            print(line) # Still prints to screen so you can see it
            
    print("\n--- DONE! Report saved to audit_report.txt ---")

# Replace with the URL of a local business you want to target!
audit_website("https://www.google.com")