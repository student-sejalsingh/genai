import google
print(f"Google package path: {google.__path__}")
try:
    from google import genai
    print("Import successful")
except ImportError as e:
    print(f"Import failed: {e}")

