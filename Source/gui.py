"""Zero-dependency local web GUI server for P04 Minesweeper Logic Solver (+10 bonus).

Provides an interactive Minesweeper board editor, algorithm runner (DPLL, Backtracking,
Local Rules), side-by-side comparison, and step-by-step replay of inference & DPLL traces.
"""

from __future__ import annotations

import json
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from Source.baselines import solve_with_backtracking, solve_with_local_rules
from Source.entailment import solve_with_dpll
from Source.models import InputValidationError, SolverOutput, Status, parse_board_dict
from Source.validator import validate_witness_models

STATIC_DIR = Path(__file__).resolve().parent / "gui_static"
TESTS_DIR = Path(__file__).resolve().parent.parent / "tests"


def list_test_boards(tests_dir: Path = TESTS_DIR) -> list[dict[str, Any]]:
    """List available JSON test boards in tests/."""
    boards: list[dict[str, Any]] = []
    if not tests_dir.exists():
        return boards

    for path in sorted(tests_dir.glob("*.json")):
        try:
            raw = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(raw, dict) or "board" not in raw:
            continue
        boards.append(
            {
                "filename": path.name,
                "name": raw.get("name", path.stem),
                "category": raw.get("category", "sample"),
                "description": raw.get("description", ""),
                "board": raw["board"],
                "total_mines": raw.get("total_mines"),
            }
        )
    return boards


def run_gui_solve(payload: dict[str, Any]) -> dict[str, Any]:
    """Execute one algorithm (or all 3) on a board payload with full trace for replay."""
    algo = str(payload.get("algo", "dpll"))
    timeout_sec = float(payload.get("timeout", 5.0))
    use_pure_literal = bool(payload.get("use_pure_literal", True))

    board_data = {
        "board": payload.get("board"),
        "total_mines": payload.get("total_mines"),
    }

    try:
        board = parse_board_dict(board_data)
    except InputValidationError as exc:
        invalid = SolverOutput(algorithm=algo, status=Status.INVALID, error=str(exc))
        return invalid.to_dict(include_trace=True)

    def run_one(name: str) -> dict[str, Any]:
        if name == "dpll":
            out, witnesses = solve_with_dpll(
                board,
                timeout_sec=timeout_sec,
                use_pure_literal=use_pure_literal,
                record_trace=True,
            )
            out.validation = validate_witness_models(board, witnesses)
            return out.to_dict(include_trace=True)
        if name == "backtracking":
            out, witnesses = solve_with_backtracking(
                board,
                timeout_sec=timeout_sec,
                record_trace=True,
            )
            out.validation = validate_witness_models(board, witnesses)
            return out.to_dict(include_trace=True)
        if name == "local":
            out = solve_with_local_rules(board, record_trace=True)
            out.validation = validate_witness_models(board, [])
            return out.to_dict(include_trace=True)
        return SolverOutput(
            algorithm=name,
            status=Status.INVALID,
            error=f"Unknown algorithm: {name}",
        ).to_dict(include_trace=True)

    if algo == "all":
        return {
            "mode": "all",
            "results": {
                "dpll": run_one("dpll"),
                "backtracking": run_one("backtracking"),
                "local": run_one("local"),
            },
        }
    return run_one(algo)


class _GUIRequestHandler(BaseHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:  # noqa: A002
        # Keep console output clean during live demos
        return

    def _send_json(self, data: Any, status: int = HTTPStatus.OK) -> None:
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _send_file(self, path: Path, content_type: str) -> None:
        if not path.exists():
            self.send_error(HTTPStatus.NOT_FOUND, "File not found")
            return
        body = path.read_bytes()
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path in ("/", "/index.html"):
            self._send_file(STATIC_DIR / "index.html", "text/html; charset=utf-8")
        elif parsed.path == "/api/tests":
            self._send_json({"boards": list_test_boards()})
        elif parsed.path == "/api/health":
            self._send_json({"status": "ok"})
        else:
            self.send_error(HTTPStatus.NOT_FOUND, "Not found")

    def do_POST(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path != "/api/solve":
            self.send_error(HTTPStatus.NOT_FOUND, "Not found")
            return

        length = int(self.headers.get("Content-Length", "0"))
        raw_body = self.rfile.read(length)
        try:
            payload = json.loads(raw_body.decode("utf-8"))
        except json.JSONDecodeError as exc:
            self._send_json(
                {"status": "INVALID", "error": f"Invalid JSON body: {exc}"},
                status=HTTPStatus.BAD_REQUEST,
            )
            return

        result = run_gui_solve(payload)
        self._send_json(result)


def launch_gui(host: str = "127.0.0.1", port: int = 8765, open_browser: bool = True) -> None:
    """Start the local GUI HTTP server and optionally open the browser."""
    server = ThreadingHTTPServer((host, port), _GUIRequestHandler)
    url = f"http://{host}:{port}"
    print(f"P04 Minesweeper Logic Solver GUI running at {url}")
    print("Press Ctrl+C to stop.")
    if open_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nGUI server stopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    launch_gui()
