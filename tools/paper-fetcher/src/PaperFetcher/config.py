from pathlib import Path
from os import getenv
from datetime import (
    datetime as dt,
    timezone as tz
)

try:
    from dotenv import load_dotenv
    # Search for .env in current directory and parent directories
    load_dotenv()
    load_dotenv(Path(__file__).resolve().parents[2] / '.env')
except ImportError:
    pass

TEMP_DIR = Path(getenv("TEMP", "/tmp")) / 'paper-fetcher' / '.temp'
LOG_DIR = Path(getenv("TEMP", "/tmp")) / 'paper-fetcher' / 'logs'

# Default output locations
DEFAULT_OUTPUT_DIR = Path("out") / "pdfs"
DEFAULT_BIB_DIR = Path("out") / "bib"
DEFAULT_MANIFEST_FILE = Path("out") / "manifest.json"

LOG_FILENAME_FMT = '%Y%m%d-%H%M%S'
LOG_TIME_FMT = '%Y-%m-%dT%H:%M:%SZ'
LOG_FILENAME = f'{dt.now(tz.utc).strftime(LOG_FILENAME_FMT)}.log'
VERBOSE = False

DEFAULT_WORKERS = 4
DEFAULT_RATE_LIMIT = 10.0  # requests per second
DEFAULT_TIMEOUT = 30       # seconds
MAX_RETRIES = 3

OPENALEX_API_KEY = getenv("OPENALEX_API_KEY", "").strip('"').strip("'")
