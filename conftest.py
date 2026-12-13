"""Navegador isolado por teste e evidências mesmo quando o cenário falha."""

import json
import re
from datetime import datetime
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from zoneinfo import ZoneInfo

import pytest
from playwright.sync_api import Error as PlaywrightError

from pages.register_page import RegisterPage


def pytest_addoption(parser):
    parser.addoption(
        "--registration-target",
        choices=("local", "external"),
        default="local",
        help="Use o formulário local (padrão) ou a demonstração externa real.",
    )


def pytest_report_header(config):
    return f"Alvo do formulário: {config.getoption('--registration-target')}"


def pytest_configure(config):
    stamp = datetime.now(ZoneInfo("America/Sao_Paulo")).strftime("%Y%m%d-%H%M%S")
    target = config.getoption("--registration-target")
    config.evidence_root = Path("evidencias/execucoes") / f"{stamp}-{target}"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "viewport": {"width": 1440, "height": 1100}}


@pytest.fixture(autouse=True)
def evidence(page, request):
    name = re.sub(r"[^a-zA-Z0-9_-]", "_", request.node.name)
    folder = request.config.evidence_root / name
    folder.mkdir(parents=True, exist_ok=True)
    steps = []

    def capture(label):
        filename = f"{len(steps) + 1:02d}-{label}.png"
        page.screenshot(
            path=folder / filename,
            full_page=True,
            mask=[page.locator('input[type="password"]')],
        )
        steps.append(filename)

    yield capture
    report = getattr(request.node, "rep_call", None)
    setup = getattr(request.node, "rep_setup", None)
    error = None
    try:
        capture("resultado")
    except (PlaywrightError, OSError) as exc:
        error = str(exc)
    selected = report or setup
    result = {
        "scenario": request.node.nodeid,
        "target": request.config.getoption("--registration-target"),
        "outcome": selected.outcome if selected else "error",
        "url": page.url,
        "screenshots": steps,
        "screenshot_error": error,
        "details": str(selected.longrepr) if selected and selected.longrepr else None,
    }
    (folder / "resultado.json").write_text(
        json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8"
    )


@pytest.fixture(scope="session")
def registration_url(pytestconfig):
    if pytestconfig.getoption("--registration-target") == "external":
        yield None
        return

    directory = Path(__file__).parent / "tests" / "demo_site"
    handler = partial(SimpleHTTPRequestHandler, directory=str(directory))
    with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server:
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_port}/Register.html"
        finally:
            server.shutdown()
            thread.join()


@pytest.fixture
def registration_page(page, registration_url):
    return RegisterPage(page).open(registration_url)


@pytest.fixture
def photo():
    return Path(__file__).parent / "data" / "avatar.png"
