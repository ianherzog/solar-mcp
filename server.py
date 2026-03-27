"""Solar MCP Server — community-sponsored FastMCP server for solar industry APIs."""

import os
import time
from collections import defaultdict

from dotenv import load_dotenv
from fastmcp import FastMCP
from starlette.middleware import Middleware as ASGIMiddleware
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse

from tools.ahj import lookup_ahj, lookup_ahj_requirements
from tools.pvwatts import lookup_pvwatts
from tools.solar_resource import lookup_solar_resource

load_dotenv()

VERSION = "1.0.0"

mcp = FastMCP(
    "Solar MCP",
    instructions=(
        "Community-sponsored MCP server providing solar industry tools: "
        "AHJ lookups (SunSpec Alliance), solar production estimates (NREL PVWatts v8), "
        "and solar resource data (NREL)."
    ),
    version=VERSION,
)

# --- Register tools ---

mcp.tool()(lookup_ahj)
mcp.tool()(lookup_ahj_requirements)
mcp.tool()(lookup_pvwatts)
mcp.tool()(lookup_solar_resource)


# --- Rate limiting middleware (60 req/min per IP) ---

RATE_LIMIT = 60
RATE_WINDOW = 60  # seconds

_rate_limit_requests: dict[str, list[float]] = defaultdict(list)


class RateLimitMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Skip rate limiting for health checks
        if request.url.path == "/solar-mcp/health":
            return await call_next(request)

        forwarded = request.headers.get("x-forwarded-for")
        if forwarded:
            ip = forwarded.split(",")[0].strip()
        else:
            ip = request.client.host if request.client else "unknown"

        now = time.monotonic()
        cutoff = now - RATE_WINDOW
        _rate_limit_requests[ip] = [t for t in _rate_limit_requests[ip] if t > cutoff]

        if len(_rate_limit_requests[ip]) >= RATE_LIMIT:
            return JSONResponse(
                {"error": "Rate limit exceeded. Max 60 requests per minute."},
                status_code=429,
                headers={"Retry-After": str(RATE_WINDOW)},
            )

        _rate_limit_requests[ip].append(now)
        return await call_next(request)


# --- Health check for ECS Fargate ---


@mcp.custom_route("/solar-mcp/health", methods=["GET"])
async def health_check(request):
    return JSONResponse({"status": "ok", "version": VERSION})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=port,
        path="/solar-mcp/mcp",
        middleware=[ASGIMiddleware(RateLimitMiddleware)],
    )
