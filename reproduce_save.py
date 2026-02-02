from scraper import save_posts
import sys

# Test data with minimal emoji to trigger potential encoding issues on Windows
test_posts = [
    {"id": 1, "content": "Hello World"},
    {"id": 2, "content": "Moltbook 🚀"}
]

print("Attempting to save posts...")
try:
    save_posts(test_posts, "test_posts.json")
    print("Save successful")
except Exception as e:
    print(f"Save failed: {e}")
    sys.exit(1)
