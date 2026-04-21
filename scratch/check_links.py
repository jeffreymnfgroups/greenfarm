import os

files_to_check = [
    "index.html",
    "contact.html",
    "facilities.html",
    "gallery.html",
    "services.html"
]

def check_links(tag, attr):
    import re
    pattern = f'{tag}[^>]+{attr}="([^"#][^"]+)"'
    for html_file in files_to_check:
        if not os.path.exists(html_file):
            continue
        with open(html_file, 'r', encoding='utf-8') as f:
            content = f.read()
            matches = re.finditer(pattern, content)
            for match in matches:
                path = match.group(1)
                # Ignore external links
                if path.startswith('http') or path.startswith('mailto:') or path.startswith('tel:'):
                    continue
                # Split path at # or ?
                base_path = path.split('#')[0].split('?')[0]
                full_path = os.path.join(os.getcwd(), base_path)
                if not os.path.exists(full_path):
                    print(f"BROKEN: {html_file} -> {path} (Base: {base_path})")

print("Checking hrefs...")
check_links('a', 'href')
print("\nChecking srcs...")
check_links('img', 'src')
check_links('script', 'src')
check_links('link', 'href')
