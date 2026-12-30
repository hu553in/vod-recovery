import pytest

from vod_recovery import common, downloads, playlist, recovery, sources

_PROXY_ENV_VARS = (
    "HTTP_PROXY",
    "HTTPS_PROXY",
    "ALL_PROXY",
    "NO_PROXY",
    "http_proxy",
    "https_proxy",
    "all_proxy",
    "no_proxy",
)


@pytest.fixture(autouse=True)
def _clear_proxy_env(monkeypatch):
    for name in _PROXY_ENV_VARS:
        monkeypatch.delenv(name, raising=False)


@pytest.fixture
def _quiet_output(monkeypatch):
    def noop(*_args, **_kwargs):
        return None

    names = (
        "print_blank",
        "print_error",
        "print_info",
        "print_progress",
        "print_success",
        "print_text",
        "print_warning",
    )
    for module in (common, downloads, playlist, recovery, sources):
        for name in names:
            if hasattr(module, name):
                monkeypatch.setattr(module, name, noop)
    return noop
