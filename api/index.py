
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

IMAGE_URL = "https://i.pinimg.com/564x/76/f6/eb/76f6eb36e0b18bfab0674f3d64b0db04.jpg"

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        query = parse_qs(urlparse(self.path).query)
        image_url = query.get("url", [IMAGE_URL])[0]

        # Chỉ cho phép URL ảnh HTTPS
        if not image_url.startswith("https://"):
            self.send_error(400, "Invalid image URL")
            return

        self.send_response(302)
        self.send_header("Location", image_url)
        self.end_headers()
