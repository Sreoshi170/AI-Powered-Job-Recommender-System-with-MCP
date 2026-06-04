from apify_client import ApifyClient
from dotenv import load_dotenv
import os

load_dotenv()

token = os.getenv("APIFY_API_TOKEN")

print("TOKEN FOUND:", bool(token))
print("TOKEN:", token[:20] if token else None)

client = ApifyClient(token)

me = client.user().get()

print(me)