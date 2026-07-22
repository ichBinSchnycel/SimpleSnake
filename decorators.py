from functools import wraps
from typing import TypeVar, Callable, Any, ParamSpec

from models import Flag

_P = ParamSpec("_P")
_F = TypeVar('_F', bound=Callable[..., None])


def ensure_flag(func: _F) -> _F:
    @wraps(func)
    def wrapper(self: Any, *args: _P.args, **kwargs: _P.kwargs) -> None:
        if not getattr(self, "_flag") or self._flag != Flag.IN_PROGRESS:
            return
        func(self, *args, **kwargs)

    return wrapper
