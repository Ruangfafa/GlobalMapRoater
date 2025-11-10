import os, sys
from pathlib import Path
from dotenv import load_dotenv

if getattr(sys, 'frozen', False):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parent.parent.parent

load_dotenv(BASE_DIR / ".env")

def get_env_path(key):
    value = os.getenv(key)
    if not value:
        raise RuntimeError(f"Missing environment variable: {key}")
    return BASE_DIR / value

#SAMPLE_CONST = os.getenv("SAMPLE_CONST")

#sample_const_list = os.getenv("ABNORMAL_XPATH")
#SAMPLE_CONST_LIST= sample_const_list.split("_;_") if sample_const_list else []