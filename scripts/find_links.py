import urllib.request
import re
from bs4 import BeautifulSoup
import ssl
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

urls_to_check = [
    'https://www.tnurbantree.tn.gov.in/acts-rules-manuals/',
    'https://www.tn.gov.in/department/16',
    'https://www.tn.gov.in/department/13'
]

for url in urls_to_check:
    print(f"--- Checking {url} ---")
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'})
    try:
        html = urllib.request.urlopen(req, context=ctx).read()
        soup = BeautifulSoup(html, 'html.parser')
        for a in soup.find_all('a', href=True):
            text = a.text.strip().lower()
            href = a['href']
            if 'pdf' in href.lower() or 'act' in text or 'rules' in text or 'tncdbr' in text:
                if not href.startswith('http'):
                    if href.startswith('/'):
                        base = url.split('//')[0] + '//' + url.split('//')[1].split('/')[0]
                        href = base + href
                    else:
                        href = url.rstrip('/') + '/' + href
                print(f"{a.text.strip()} : {href}")
    except Exception as e:
        print(f"Failed {url}: {e}")
