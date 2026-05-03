
# ===============================TASK 3 TASK AUTOMATION =================================
import os
import re
import shutil
from pathlib import Path


#  TASK A: Move all .jpg files to a new folder

def task_a_move_jpg():
    """Move all .jpg files from a source folder to a destination folder."""
    print("\n    TASK A: Move .jpg Files")
    print("  " + "─" * 46)

    source = input("  Source folder path: ").strip()
    destination = input("  Destination folder path: ").strip()

    source_path = Path(source)
    dest_path = Path(destination)

    # Validate source
    if not source_path.exists() or not source_path.is_dir():
        print(f"\n    Source folder not found: '{source}'")
        return

    # Create destination if it doesn't exist
    dest_path.mkdir(parents=True, exist_ok=True)

    jpg_files = list(source_path.glob("*.jpg")) + list(source_path.glob("*.JPG"))

    if not jpg_files:
        print("\n    No .jpg files found in the source folder.")
        return

    moved = 0
    skipped = 0
    print(f"\n  Found {len(jpg_files)} .jpg file(s). Moving...\n")

    for file in jpg_files:
        target = dest_path / file.name
        if target.exists():
            print(f"    Skipped (already exists): {file.name}")
            skipped += 1
        else:
            shutil.move(str(file), str(target))
            print(f"  ✅  Moved: {file.name}")
            moved += 1

    print(f"\n  Done! Moved: {moved} | Skipped: {skipped}")
    print(f"  Files are in: {dest_path.resolve()}")

#  TASK B: Extract email addresses from a .txt file

# Robust email regex pattern
EMAIL_PATTERN = re.compile(
    r"[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}"
)


def task_b_extract_emails():
    """Extract all email addresses from a .txt file and save them."""
    print("\n    TASK B: Extract Email Addresses")
    print("  " + "─" * 46)

    demo = input("  Use demo sample file? (y/n): ").strip().lower()

    if demo == "y":
        demo_path = "sample_emails.txt"
        with open(demo_path, "w") as f:
            f.write(
                "Contact us at support@codealpha.com or admin@example.org\n"
                "Reach Alice at alice.smith@gmail.com for Python queries.\n"
                "Invalid: not-an-email, missing@, @nodomain\n"
                "Also valid: bob.jones+work@company.co.uk\n"
                "Spam ignored: test@test.com and dev@intern.io\n"
            )
        source_file = demo_path
        print(f"  ✅  Demo file created: {demo_path}")
    else:
        source_file = input("  Enter path to .txt file: ").strip()

    source_path = Path(source_file)
    if not source_path.exists():
        print(f"\n    File not found: '{source_file}'")
        return

    with open(source_path, "r", encoding="utf-8") as f:
        content = f.read()

    emails_found = list(dict.fromkeys(EMAIL_PATTERN.findall(content)))  # unique, ordered

    if not emails_found:
        print("\n    No email addresses found in the file.")
        return

    # Output file
    output_file = "extracted_emails.txt"
    with open(output_file, "w") as f:
        f.write(f"Emails extracted from: {source_path.resolve()}\n")
        f.write(f"Total found: {len(emails_found)}\n")
        f.write("=" * 40 + "\n")
        for email in emails_found:
            f.write(email + "\n")

    print(f"\n  ✅  Found {len(emails_found)} unique email(s):\n")
    for email in emails_found:
        print(f"     → {email}")
    print(f"\n    Saved to: {output_file}")

#  TASK C: Scrape webpage title and save it

def task_c_scrape_title():
    """Fetch the <title> of a webpage and save it to a file."""
    print("\n    TASK C: Scrape Webpage Title")
    print("  " + "─" * 46)

    try:
        import requests
    except ImportError:
        print("\n    'requests' library not installed.")
        print("  Run:  pip install requests")
        return

    url = input("  Enter URL (e.g. https://python.org): ").strip()

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    print(f"\n    Fetching {url} ...")

    try:
        response = requests.get(url, timeout=10,
                                headers={"User-Agent": "Mozilla/5.0"})
        response.raise_for_status()
    except requests.exceptions.ConnectionError:
        print("    Could not connect. Check the URL or your internet.")
        return
    except requests.exceptions.Timeout:
        print("    Request timed out.")
        return
    except requests.exceptions.HTTPError as e:
        print(f"    HTTP error: {e}")
        return

    # Extract title using regex
    title_match = re.search(
        r"<title[^>]*>(.*?)</title>", response.text, re.IGNORECASE | re.DOTALL
    )
    title = title_match.group(1).strip() if title_match else "No <title> found"

    # Clean HTML entities
    title = re.sub(r"&amp;", "&", title)
    title = re.sub(r"&lt;", "<", title)
    title = re.sub(r"&gt;", ">", title)
    title = re.sub(r"&#\d+;", "", title)

    print(f"  ✅  Title found: {title}")

    # Save to file
    output_file = "scraped_title.txt"
    from datetime import datetime
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"URL   : {url}\n")
        f.write(f"Title : {title}\n")
        f.write(f"Time  : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    print(f"    Saved to: {output_file}")

#  MAIN MENU

def main():
    while True:
        print("\n" + "═" * 52)
        print("    🤖  TASK AUTOMATION SCRIPTS  🤖")
        print("        CodeAlpha Python Internship")
        print("═" * 52)
        print("  [A] Move .jpg files to a folder")
        print("  [B] Extract emails from a .txt file")
        print("  [C] Scrape a webpage title")
        print("  [Q] Quit")
        print("═" * 52)

        choice = input("  Select task (A/B/C/Q): ").strip().upper()

        if choice == "A":
            task_a_move_jpg()
        elif choice == "B":
            task_b_extract_emails()
        elif choice == "C":
            task_c_scrape_title()
        elif choice == "Q":
            print("\n  Goodbye! \n")
            break
        else:
            print("    Invalid choice. Please enter A, B, C, or Q.")


if __name__ == "__main__":
    main()
