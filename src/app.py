import sys

from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from loguru import logger

logger.remove()
logger.add(
    sys.stderr,
    level="TRACE",
)


logger.trace("Tracing something fine-grained")
logger.debug("Debug event with context")
logger.info("App started")


app = FastAPI(
    title="Note App",
    version="1.0.0",
    description="A simple note-taking application API built with FastAPI + MCP server.",
)


@app.get(
    "/",
    summary="Redirect to API documentation",
    description="Redirects the root URL to the API documentation for easy access.",
    tags=["Documentation"],
)
def docs_redirect() -> RedirectResponse:
    return RedirectResponse(url="/docs")



