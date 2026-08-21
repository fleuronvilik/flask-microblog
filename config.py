import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY") or "cd3bc82740de81b4a7ec4ae3fc2d578aa758ad70f7cdc5f9b3500dfc333e68fb"
