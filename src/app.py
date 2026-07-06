import sys

from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
from fastapi_mcp import AuthConfig, FastApiMCP
from loguru import logger

from src.modules.auth.route import router as auth_router
from src.modules.auth.service import get_current_user
from src.modules.note.route import router as note_router
from src.sqlalchemy.base_model import SqlAlchemyBaseModel
from src.sqlalchemy.service import engine

logger.remove()
logger.add(
    sys.stderr,
    level="TRACE",
)


logger.trace("Tracing something fine-grained")
logger.debug("Debug event with context")
logger.info("App started")

SqlAlchemyBaseModel.metadata.create_all(engine)

app = FastAPI(
    title="Note App",
    version="1.0.0",
    description="A simple note-taking application API built with FastAPI + MCP server.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["mcp-session-id"],
)


@app.get(
    "/",
    summary="Redirect to API documentation",
    description="Redirects the root URL to the API documentation for easy access.",
    tags=["Documentation"],
)
def docs_redirect() -> RedirectResponse:
    return RedirectResponse(url="/docs")


app.include_router(auth_router, prefix="/auth")
app.include_router(note_router, prefix="/notes")

mcp = FastApiMCP(
    app,
    name="Note App MCP",
    description="Exposes the note-taking API as MCP tools for agents.",
    include_tags=["Note"],
    auth_config=AuthConfig(
        dependencies=[Depends(get_current_user)],
    ),
    headers=["authorization"],
)
mcp.mount_http()



