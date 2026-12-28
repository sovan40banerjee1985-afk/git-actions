import os

from dotenv import load_dotenv

load_dotenv()

def get_api_key():
    return os.getenv("MY_API_KEY")

def get_app_env():
    return os.getenv("APP_ENV","development")

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b