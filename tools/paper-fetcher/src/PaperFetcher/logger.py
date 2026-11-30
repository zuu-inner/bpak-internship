import sys
from pathlib import Path
from datetime import (
    datetime as dt,
    timezone as tz
)
from PaperFetcher.config import LOG_TIME_FMT, LOG_FILENAME, LOG_DIR
from PaperFetcher.models.LogLevel import LogLevel
import PaperFetcher.config as config


def write_log(lvl: LogLevel, message: str = '') -> Path:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    now_utc = dt.now(tz.utc).strftime(LOG_TIME_FMT)
    target_logfile = LOG_DIR / LOG_FILENAME
    line = f'[{lvl.name}] {now_utc} {message}'.rstrip()

    try:
        with open(target_logfile, 'a', encoding='utf-8') as fp:
            fp.write(f'{line}\n')
    except Exception:
        pass

    if config.VERBOSE or lvl in (LogLevel.WARNING, LogLevel.ERROR):
        stream = sys.stderr if lvl in (LogLevel.WARNING, LogLevel.ERROR) else sys.stdout
        print(line, file=stream)

    return target_logfile
