import uvicorn
from functions.local_api import app

if __name__ == "__main__":
    uvicorn.run("functions.local_api:app", host="0.0.0.0", port=8000, reload=False)

