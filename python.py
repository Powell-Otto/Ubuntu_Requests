import requests
import os
from urllib.parse import urlparse

def fetch_image(url):
    """Download one image from a given URL and save it."""
    try:
        # Make sure folder exists
        os.makedirs("Fetched_Images", exist_ok=True)

        # Fetch image
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Extract filename or generate one
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        if not filename:  # if URL ends with /
            filename = "downloaded_image.jpg"

        filepath = os.path.join("Fetched_Images", filename)

        # Avoid duplicates by renaming
        base, ext = os.path.splitext(filename)
        counter = 1
        while os.path.exists(filepath):
            filename = f"{base}_{counter}{ext or '.jpg'}"
            filepath = os.path.join("Fetched_Images", filename)
            counter += 1

        # Save file in binary mode
        with open(filepath, "wb") as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}\n")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error fetching {url}: {e}\n")
    except Exception as e:
        print(f"✗ Error fetching {url}: {e}\n")


def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    # Ask for multiple URLs
    urls = input("Please enter one or more image URLs (comma-separated): ")

    # Split input into individual links
    url_list = [u.strip() for u in urls.split(",") if u.strip()]

    if not url_list:
        print("✗ No valid URLs entered.")
        return

    for url in url_list:
        fetch_image(url)

    print("Connection strengthened. Community enriched.")


if __name__ == "__main__":
    main()

