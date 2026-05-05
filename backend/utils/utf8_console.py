import sys as _sys
"""
强制将 Python 程序的标准输出（stdout）和标准错误（stderr）的编码格式设置为 UTF-8。
Compatibility and behavior notes
sys.stdout.reconfigure(...) exists in CPython 3.7+ (it’s an attribute on the TextIOWrapper used by sys.stdout/stderr). If the process' stdout/stderr is replaced by something else (a file-like object without reconfigure), the code safely skips it because of the callable check.
errors="replace" means undecodable/uncodable bytes are replaced with the Unicode replacement character (or otherwise handled), preventing exceptions but altering the output. If you prefer to see escapes instead, use errors="backslashreplace".
"""
def console_utf():
    for _s in ("stdout", "stderr"):
        _r = getattr(getattr(_sys, _s, None), "reconfigure", None)
        if callable(_r):
            _r(encoding="utf-8", errors="replace")