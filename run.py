from app.main import run
import sys

if __name__ == "__main__":
    # return a proper exit code so callers and CI can detect failures
    sys.exit(run())
