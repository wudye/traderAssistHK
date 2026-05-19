import ipaddress
import os
from dotenv import load_dotenv
from fastapi import Request, Security, HTTPException,status

load_dotenv()
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer


# it does not automatically return a 403 error. Instead, it returns Non
_security = HTTPBearer(auto_error=False)
_API_KEY = os.getenv("API_AUTH_KEY")


def _configured_api_key() -> str:
    return os.getenv("API_AUTH_KEY")


async def require_auth(cred: HTTPAuthorizationCredentials = Security(_security)) -> None:
    api_key = _configured_api_key()
    if not api_key:
        return
    if not cred or cred.credentials != api_key:
        raise HTTPException(status_code=401, detail="Unauthorized")

def _is_local_client(request: Request):
    host = request.client.host if request.client else ""
    if host in {"localhost", "testclient"}:
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False

async def require_local_or_auth(
        request: Request,
        cred: HTTPAuthorizationCredentials = Security(_security)
) -> None:
    if _configured_api_key():
        await require_auth(cred)
        return
    if not _is_local_client(request):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Settings access require api_auth_key or localhost"
        )

