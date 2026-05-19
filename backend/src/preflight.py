
import os

from typing import  List, Optional
from rich.console import Console
from rich.table import Table
from .preflights.check_result import CheckResult
from .preflights import check_llm_provider
from .preflights import check_okx

def _check_yfinance() -> CheckResult:
    try:
        import yfinance
    except ImportError:
        return CheckResult(
            name="yfinance",
            status="skipped",
            message="package not installed",
            impact="US/HK equity backtest unavailable",
        )

    try:
        import yfinance as yf
        ticker = yf.Ticker("AAPL")
        info = ticker.fast_info
        if hasattr(info, "last_price") and info.last_price:
            return CheckResult(name="yfinance", status="ready", message="reachable", impact="")
        return CheckResult(name="yfinance", status="ready", message="reachable (no price data)", impact="")
    except Exception as exc:
        return CheckResult(
            name="yfinance",
            status="error",
            message=f"{type(exc).__name__}: {exc}",
            impact="US/HK equity backtest unavailable",
        )

def _check_baostock() -> CheckResult:
    try:
        import baostock
    except ImportError:
        return CheckResult(
            name="baostock",
            status="skipped",
            message="package not installed",
            impact="US/HK equity backtest unavailable",
        )
    return CheckResult(name="baostock", status="ready", message="installed", impact="")


def _check_akshare() -> CheckResult:
    """Check akshare availability."""
    try:
        import akshare  # noqa: F401
    except ImportError:
        return CheckResult(
            name="akshare",
            status="skipped",
            message="package not installed",
            impact="A-share/forex fallback unavailable",
        )
    return CheckResult(name="akshare", status="ready", message="installed", impact="")


_STATUS_DISPLAY = {
    "ready": ("[green]OK[/green]", "green"),
    "error": ("[red]FAIL[/red]", "red"),
    "not_configured": ("[yellow]N/A[/yellow]", "yellow"),
    "skipped": ("[dim]SKIP[/dim]", "dim"),
}



def _check_ccxt() -> CheckResult:
    """Check ccxt availability."""
    try:
        import ccxt  # noqa: F401
    except ImportError:
        return CheckResult(
            name="ccxt",
            status="skipped",
            message="package not installed",
            impact="crypto fallback unavailable",
        )
    return CheckResult(name="ccxt", status="ready", message="installed", impact="")


def run_preflight(console: Optional[Console] = None) -> List[CheckResult]:
    """
    run all the preflights checks and print results

    Args:
        console: rich console, creates one if not provided

    Returns:
        list of check results
    """

    if console is None:
        console = Console()

    checks = [
        check_llm_provider,
        check_okx,
        _check_yfinance,
        _check_baostock,
        _check_akshare,
        _check_ccxt,
    ]
    result: List[CheckResult] = []
    for check_fn in checks:
        result.append(check_fn())

    table = Table(show_header=False, show_edge=False, padding=(0,1), expand=False)
    table.add_column(width=4)
    table.add_column(width=18)
    table.add_column()

    for r in result:
        icon, color  = _STATUS_DISPLAY[r.status]
        detail = r.message
        if r.status in ("error", "not_configured") and r.impact:
            detail = f"{r.message} ({r.impact})"
        table.add_row(icon, f"[{color}]{r.name}[/{color}]", f"[{color}]{detail}[/{color}]")
    console.print()
    console.print("[bold]Preflight[/bold] results")
    console.print(table)


    has_critical = any(r.critical and r.status != "ready" for r in result)
    if has_critical:
        console.print("\n[bold red]Critical check failed - agent cannot start without a working LLM provider.[/bold red]")
        console.print("[dim]  See: agent/.env.example for configuration reference[/dim]")
    else:
        ready_count = sum(1 for r in result if r.status == "ready")
        console.print(f"\n[dim]{ready_count}/{len(result)} services ready[/dim]")
    console.print()
    return result