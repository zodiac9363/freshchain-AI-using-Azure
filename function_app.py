import os
import sys

# Ensure root directory is accessible by Azure Functions host
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from functions.function_app import app

