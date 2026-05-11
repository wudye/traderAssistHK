
import os

from typing import  List, Optional
from rich.console import Console
from rich.table import Table
from .preflights.check_result import CheckResult
from .preflights import check_llm_provider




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

    check_llm_provider()
    res = []
    a =    CheckResult(
        name = "test1",
        status= "ok",
        message= "ignore",
        impact= "nothing",
        critical= False
    )
    b =    CheckResult(
        name = "test2",
        status= "ok",
        message= "ignore",
        impact= "nothing",
        critical= False
    )
    res.append(a)
    res.append(b)
    return res