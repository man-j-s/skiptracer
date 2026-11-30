from urllib.parse import urlparse

PLATFORMS = {
    "linkedin.com": "linkedin",
    "facebook.com": "facebook",
    "instagram.com": "instagram",
    "tiktok.com": "tiktok",
    "youtube.com": "youtube",
    "x.com": "x",
    "twitter.com": "x",
    "canada411.ca": "directory",
}

def classify_url(url):
    domain = urlparse(url).netloc.lower()
    for site, label in PLATFORMS.items():
        if domain == site or domain.endswith("." + site):
            return label
        return "web"