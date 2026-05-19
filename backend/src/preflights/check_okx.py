from .check_result import CheckResult
import requests

def check_okx() -> CheckResult:
    try:
        resp = requests.get(
            "https://www.okx.com/api/v5/market/candles",
            params={"instId": "BTC-USDT", "bar": "1D", "limit": "1"},
            timeout=10,
        )

        data = resp.json()
        if data.get("code") == "0":
            return CheckResult(
                name="OKX api",
                status="ready",
                message="reachable",
                impact=""
            )
        return CheckResult(
            name="OKX API",
            status="error",
            message=f"API returned code={data.get('code')}: {data.get('msg', '')}",
            impact="crypto backtest unavailable",
        )
    except Exception as exc:
        return CheckResult(
            name="OKX API",
            status="error",
            message=f"{type(exc).__name__}: {exc}",
            impact="crypto backtest unavailable",
        )