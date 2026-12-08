"""Command-line interface for P04 Minesweeper Logic Solver."""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

from Source.baselines import solve_with_backtracking, solve_with_local_rules
from Source.entailment import solve_with_dpll
from Source.models import (
    BoardInput,
    InputValidationError,
    SolverOutput,
    Status,
    load_board_file,
)
from Source.validator import validate_run


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="P04 Minesweeper Logic Solver (Propositional KB, CNF, DPLL & Baselines)",
    )
    parser.add_argument(
        "--input",
        "-i",
        required=False,
        default=None,
        help="Path to input JSON file containing the Minesweeper board.",
    )
    parser.add_argument(
        "--gui",
        action="store_true",
        help="Launch the interactive web GUI with step-by-step replay (+10 bonus).",
    )
    parser.add_argument(
        "--port",
        type=_port_number,
        default=8765,
        help="Port for the local GUI server (default: 8765; 0 = ephemeral).",
    )
    parser.add_argument(
        "--output",
        "-o",
        default=None,
        help="Optional path to write JSON output.",
    )
    parser.add_argument(
        "--algo",
        choices=["dpll", "backtracking", "local", "all"],
        default="dpll",
        help="Algorithm to run (default: dpll).",
    )
    parser.add_argument(
        "--timeout",
        type=_finite_nonnegative_float,
        default=30.0,
        help="Time limit in seconds per algorithm run (default: 30.0).",
    )
    parser.add_argument(
        "--memory-limit",
        type=_finite_nonnegative_float,
        default=None,
        help="Optional memory limit in MB (reports OUT_OF_MEMORY if exceeded).",
    )
    parser.add_argument(
        "--save-sat",
        default=None,
        help="Optional path to save SAT query results and assignments (JSON).",
    )
    parser.add_argument(
        "--trace",
        action="store_true",
        help="Include inference and solver trace in the output.",
    )
    parser.add_argument(
        "--no-pure-literal",
        action="store_true",
        help="Disable pure literal elimination in DPLL.",
    )
    return parser


def _finite_nonnegative_float(text: str) -> float:
    try:
        value = float(text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"not a number: {text!r}") from exc
    if not math.isfinite(value) or value < 0:
        raise argparse.ArgumentTypeError(
            f"must be a finite non-negative number, got {text!r}"
        )
    return value


def _port_number(text: str) -> int:
    try:
        value = int(text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"not an integer: {text!r}") from exc
    if value < 0 or value > 65535:
        raise argparse.ArgumentTypeError("port must be between 0 and 65535")
    return value


def _reject_directory_target(parser: argparse.ArgumentParser, path: str | None, label: str) -> None:
    if path is None:
        return
    target = Path(path)
    if target.exists() and target.is_dir():
        parser.error(f"{label} must be a file path, not a directory: {target}")


def _run_algorithm(
    board: BoardInput,
    algo: str,
    args: argparse.Namespace,
) -> SolverOutput:
    if algo == "dpll":
        output, witnesses = solve_with_dpll(
            board,
            timeout_sec=args.timeout,
            memory_limit_mb=args.memory_limit,
            use_pure_literal=not args.no_pure_literal,
            record_trace=args.trace,
            save_sat_path=args.save_sat,
        )
        output.validation = validate_run(board, output, witnesses)
        return output

    if algo == "backtracking":
        output, witnesses = solve_with_backtracking(
            board,
            timeout_sec=args.timeout,
            memory_limit_mb=args.memory_limit,
            record_trace=args.trace,
        )
        output.validation = validate_run(board, output, witnesses)
        return output

    if algo == "local":
        output = solve_with_local_rules(
            board,
            timeout_sec=args.timeout,
            memory_limit_mb=args.memory_limit,
            record_trace=args.trace,
        )
        output.validation = validate_run(board, output, [])
        return output

    return SolverOutput(
        algorithm=algo,
        status=Status.INVALID,
        board_size=(board.height, board.width),
        total_mines=board.total_mines,
        error=f"Unknown algorithm: '{algo}'.",
    )


def main(argv: list[str] | None = None) -> int:
    # Keep JSON output valid UTF-8 even when the host console uses a legacy
    # code page (e.g. cp932 on Japanese Windows).
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (AttributeError, OSError, ValueError):
                pass

    parser = build_parser()
    args = parser.parse_args(argv)

    if args.gui:
        from Source.gui import launch_gui

        launch_gui(port=args.port)
        return 0

    if not args.input:
        parser.error("the following arguments are required: --input/-i (or pass --gui)")

    _reject_directory_target(parser, args.output, "--output")
    _reject_directory_target(parser, args.save_sat, "--save-sat")

    try:
        board = load_board_file(args.input)
    except InputValidationError as exc:
        invalid_out = SolverOutput(
            algorithm=args.algo,
            status=Status.INVALID,
            error=str(exc),
        )
        payload = invalid_out.to_dict(include_trace=args.trace)
        _emit_output(payload, args.output)
        return 1

    algos = ["dpll", "backtracking", "local"] if args.algo == "all" else [args.algo]
    results = [
        _run_algorithm(board, algo, args).to_dict(include_trace=args.trace) for algo in algos
    ]
    payload = results[0] if len(results) == 1 else {"results": results}

    try:
        _emit_output(payload, args.output)
    except OSError as exc:
        parser.error(f"cannot write output file: {exc}")
    return 0


def _emit_output(payload: dict, output_path: str | None) -> None:
    text = json.dumps(payload, indent=2, ensure_ascii=False)
    if output_path:
        out = Path(output_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    sys.exit(main())
