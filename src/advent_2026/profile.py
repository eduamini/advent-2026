# ------------------------------------------------------------------------------------ #
#   +----------------+
#   |  profiling.py  |
#   +----------------+
# Profiling-related functions.

# ------------------------------------------------------------------------------------ #
#   +-----------+
#   |  IMPORTS  |
#   +-----------+

# standard library packages
import functools
import pstats
import sys
import time
from collections.abc import Callable
from functools import wraps
from io import StringIO
from profiling.tracing import Profile
from typing import ParamSpec, TypeVar, overload

# local packages
from advent_2026 import config

# ------------------------------------------------------------------------------------ #
#   +-------------+
#   |  CONSTANTS  |
#   +-------------+
MainFunc = Callable[[], None]
"""Typing profiler wrapped function"""


# ------------------------------------------------------------------------------------ #
#   +-----------------------------+
#   |  FUNCTION: _is_debugging()  |
#   +-----------------------------+
def _is_debugging() -> bool:
    """Check whether script is run in debug mode, in which case disable profiling

    Returns:
        bool: is debugging flag
    """
    # classic trace-based debuggers (pdb, older pydevd/debugpy)
    if sys.gettrace() is not None:
        return True

    # Python 3.12+ debuggers registered via sys.monitoring
    mon = getattr(sys, "monitoring", None)
    return bool(mon is not None and mon.get_tool(mon.DEBUGGER_ID) is not None)


# ------------------------------------------------------------------------------------ #
#   +--------------------------------------------+
#   |  FUNCTION: profile(func, profile_enabled)  |
#   +--------------------------------------------+
@overload
def profile(func: MainFunc, /) -> MainFunc: ...
@overload
def profile(
    *, profile_enabled: bool = config.PROFILING
) -> Callable[[MainFunc], MainFunc]: ...
def profile(
    func: MainFunc | None = None,
    /,
    *,
    profile_enabled: bool = True,
) -> MainFunc | Callable[[MainFunc], MainFunc]:
    """Profile decorator factory

    Args:
        func (MainFunc | None, optional): main function. Defaults to None.
        profile_enabled (bool, optional): flag for enabling profiling. Defaults to True.

    Returns:
        MainFunc | Callable[[MainFunc], MainFunc]: main function
    """

    #   +----------------+
    #   |  decorator(f)  |
    #   +----------------+
    def decorator(f: MainFunc) -> MainFunc:
        """Function decorator

        Args:
            f (MainFunc): main function

        Returns:
            MainFunc: same main function
        """

        #   +-------------+
        #   |  wrapper()  |
        #   +-------------+
        @wraps(f)
        def wrapper() -> None:
            """Function wrapper, enable / disable profiling on demand"""

            # skip profiling if debugging or not enabled
            if not profile_enabled or _is_debugging():
                f()
                return

            #  otherwise, build profiler and start
            profiler = Profile()
            profiler.enable()

            try:  # try main function call
                f()

            finally:  # if no errors, print profiling results
                profiler.disable()
                s = StringIO()

                print()

                stats = pstats.Stats(profiler, stream=s)
                stats.strip_dirs()  # "/very/long/path/module.py" -> "module.py"
                stats.sort_stats(pstats.SortKey.CUMULATIVE)
                stats.print_stats(config.MAX_ROWS)  # only the top 15 rows

                print(s.getvalue())

        return wrapper

    if func is not None:  # used as bare @profile
        return decorator(func)

    return decorator  # used as @profile(...)


P = ParamSpec("P")
R = TypeVar("R")


# ------------------------------------------------------------------------------------ #
#   +----------------------------------+
#   |  FUNCTION: profile_simple(func)  |
#   +----------------------------------+
@overload
def profile_simple[**P, R](func: Callable[P, R], /) -> Callable[P, R]: ...
@overload
def profile_simple(
    func: None = None,
    /,
    *,
    label: str | None = None,
    printer: Callable[[str], object] = print,
) -> Callable[[Callable[P, R]], Callable[P, R]]: ...


def profile_simple[**P, R](
    func: Callable[P, R] | None = None,
    /,
    *,
    label: str | None = None,
    printer: Callable[[str], object] = print,
) -> Callable[P, R] | Callable[[Callable[P, R]], Callable[P, R]]:
    """Measure a function's elapsed time with time.perf_counter().

    Usable as @timed or @timed(label="...", printer=logger.info).
    """

    def decorator(fn: Callable[P, R]) -> Callable[P, R]:
        name = label or getattr(fn, "__qualname__", repr(fn))

        @functools.wraps(fn)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            start = time.perf_counter()
            try:
                return fn(*args, **kwargs)
            finally:
                elapsed = time.perf_counter() - start
                print()
                printer(f"{name} took {elapsed * 1000:.3f} ms")

        return wrapper

    return decorator(func) if func is not None else decorator
