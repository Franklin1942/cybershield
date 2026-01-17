# Initialize the app package
from fastapi import FastAPI

app = FastAPI(title="Cyber Shield AI API")

# Import routes
from . import main