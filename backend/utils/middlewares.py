import asyncio
import os
import uuid

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi import Request
import logging
import time

from langgraph_sdk.auth.exceptions import HTTPException
from openai import responses

logger = logging.getLogger(__name__)

# ── 不需要打印日志的路径（避免刷屏） ──
_QUIET_HTTP_PATHS = frozenset({
    "/",
    "/health",
    "/favicon.ico",
    "/openapi.json",
    "/docs",
    "/redoc",
})

def setup_cors(app: FastAPI) -> None:
        """配置 CORS 跨域中间件"""
        origins = os.getenv(
            "CORS_ORIGINS",
            "http://localhost:3000,http://localhost:5173,http://localhost:8000,"
            "http://127.0.0.1:3000,http://127.0.0.1:5173,http://127.0.0.1:8000",
        ).split(",")

        app.add_middleware(
            CORSMiddleware,
            allow_origins=origins,
            allow_credentials=True,
            allow_methods=["*"],
            allow_headers=["*"],
        )

def setup_trusted_host(app: FastAPI) -> None:
    """配置可信 Host 中间件，防止 Host 头攻击"""
    allowed_hosts = os.getenv(
        "ALLOWED_HOSTS",
        "localhost,127.0.0.1,*.tradeassisthk.com",
    ).split(",")

    app.add_middleware(
        TrustedHostMiddleware,
        allowed_hosts=[h.strip() for h in allowed_hosts],
    )


def setup_gzip(app: FastAPI) -> None:
    """配置 GZip 压缩中间件"""
    app.add_middleware(
        GZipMiddleware,
        minimum_size=1000,  # 1KB 以上才压缩
    )


def setup_logger(app: FastAPI) -> None:
    """
    配置 HTTP 请求日志中间件。

    使用 @app.middleware("http") 装饰器定义，
    不能用 app.add_middleware() 添加。
    """
    @app.middleware("http")
    async def log_requests(request: Request, call_next):
        path = str(request.url.path or "")

        # 安静路径不做日志
        quiet = path in _QUIET_HTTP_PATHS
        if not quiet:
            logger.info(f"{request.method} {path}")

        #  调用下一个中间件/路由处理器（服务器执行实际业务逻辑）
        response = await call_next(request)

        if not quiet:
            logger.info(
                f"{request.method} {path} -> {response.status_code} "
            )

        return response

def setup_id(app: FastAPI) -> None:
    @app.middleware("http")
    async def set_request_id(request: Request, call_next):
        request_id = str(uuid.uuid4())[:8]
        request.state.request_id = request_id
        response = await call_next(request)
        response.headers["X-Request-ID"] = request_id
        return response

def setup_monitor(app:FastAPI) -> None:
    @app.middleware("http")
    async def performance_middleware(request: Request, call_next):
        start = time.time()
        response = await call_next(request)
        elapsed = time.time() - start
        return response

def setup_timeout(app: FastAPI) -> None:
    @app.middleware("http")
    async def timeout_middleware(request: Request, call_next):
        try:
            response = await asyncio.wait_for(call_next(request), timeout=30.0)
            return response
        except asyncio.TimeoutError:
            logger.error(f"time out: {request.method} {request.url.path}")
            raise HTTPException(status_code=504, detail="request timeout")

def setup_middlewares(app: FastAPI) -> None:
    setup_cors(app)
    setup_gzip(app)
    setup_trusted_host(app)
    setup_logger(app)
    setup_id(app)
    setup_monitor(app)
    setup_timeout(app)