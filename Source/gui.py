"""Zero-dependency local web GUI server for P04 Minesweeper Logic Solver (+10 bonus).

Provides an interactive Minesweeper board editor, algorithm runner (DPLL, Backtracking,
Local Rules), side-by-side comparison, and step-by-step replay of inference & DPLL traces.
"""

from __future__ import annotations

import json
import math
import webbrowser
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

from Source.baselines import solve_with_backtracking, solve_with_local_rules
from Source.entailment import solve_with_dpll
from Source.models import InputValidationError, SolverOutput, Status, parse_board_dict
from Source.validator import validate_run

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
                "description_vi": raw.get("description_vi", raw.get("description", "")),
                "board": raw["board"],
                "total_mines": raw.get("total_mines"),
            }
        )
    return boards


def run_gui_solve(payload: dict[str, Any]) -> dict[str, Any]:
    """Execute one algorithm (or all 3) on a board payload with full trace for replay."""
    if not isinstance(payload, dict):
        return SolverOutput(
            algorithm="unknown",
            status=Status.INVALID,
            error="Request body must be a JSON object.",
        ).to_dict(include_trace=True)

    algo = str(payload.get("algo", "dpll"))
    if algo not in ("dpll", "backtracking", "local", "all"):
        return SolverOutput(
            algorithm=algo,
            status=Status.INVALID,
            error=f"Unknown algorithm: {algo}",
        ).to_dict(include_trace=True)

    try:
        timeout_sec = float(payload.get("timeout", 30.0))
    except (TypeError, ValueError):
        return SolverOutput(
            algorithm=algo,
            status=Status.INVALID,
            error="'timeout' must be a number.",
        ).to_dict(include_trace=True)
    if not math.isfinite(timeout_sec) or timeout_sec < 0:
        return SolverOutput(
            algorithm=algo,
            status=Status.INVALID,
            error="'timeout' must be a finite non-negative number.",
        ).to_dict(include_trace=True)

    raw_pure = payload.get("use_pure_literal", True)
    if not isinstance(raw_pure, bool):
        return SolverOutput(
            algorithm=algo,
            status=Status.INVALID,
            error="'use_pure_literal' must be a boolean.",
        ).to_dict(include_trace=True)
    use_pure_literal = raw_pure

    raw_memory = payload.get("memory_limit_mb")
    memory_limit_mb: float | None
    if raw_memory is None:
        memory_limit_mb = None
    else:
        try:
            memory_limit_mb = float(raw_memory)
        except (TypeError, ValueError):
            return SolverOutput(
                algorithm=algo,
                status=Status.INVALID,
                error="'memory_limit_mb' must be a number or null.",
            ).to_dict(include_trace=True)
        if not math.isfinite(memory_limit_mb) or memory_limit_mb < 0:
            return SolverOutput(
                algorithm=algo,
                status=Status.INVALID,
                error="'memory_limit_mb' must be finite and non-negative.",
            ).to_dict(include_trace=True)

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
                memory_limit_mb=memory_limit_mb,
                use_pure_literal=use_pure_literal,
                record_trace=True,
            )
            out.validation = validate_run(board, out, witnesses)
            return out.to_dict(include_trace=True)
        if name == "backtracking":
            out, witnesses = solve_with_backtracking(
                board,
                timeout_sec=timeout_sec,
                memory_limit_mb=memory_limit_mb,
                record_trace=True,
            )
            out.validation = validate_run(board, out, witnesses)
            return out.to_dict(include_trace=True)
        if name == "local":
            out = solve_with_local_rules(
                board,
                timeout_sec=timeout_sec,
                memory_limit_mb=memory_limit_mb,
                record_trace=True,
            )
            out.validation = validate_run(board, out, [])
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
    try:
        server = ThreadingHTTPServer((host, port), _GUIRequestHandler)
    except OSError as exc:
        raise SystemExit(
            f"Không mở được GUI tại {host}:{port}: {exc}. "
            "Cổng có thể đang bận; thử --port 8766."
        ) from exc
    actual_port = server.server_address[1]
    url = f"http://{host}:{actual_port}"
    print(f"GUI P04 đang chạy tại {url}")
    print("Nhấn Ctrl+C để dừng.")
    if open_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nĐã dừng GUI.")
    finally:
        server.server_close()


if __name__ == "__main__":
    launch_gui()
