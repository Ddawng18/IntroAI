"""Generate the 14+ reproducible benchmark boards (4x4 to 10x10) and invalid test."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable


def _build_board_from_ground_truth(
    height: int,
    width: int,
    mines: set[tuple[int, int]],
    opened: set[tuple[int, int]],
    flagged: set[tuple[int, int]] | None = None,
) -> list[str]:
    """Construct a guaranteed-valid Minesweeper observation board from a ground-truth mine map."""
    flagged = flagged or set()
    assert not (mines & opened), "Opened cell cannot be a mine."
    assert flagged <= mines, "Flagged cell must be a real mine in a valid board."

    rows: list[str] = []
    for r in range(height):
        chars: list[str] = []
        for c in range(width):
            if (r, c) in flagged:
                chars.append("F")
            elif (r, c) in opened:
                count = sum(
                    1
                    for dr in (-1, 0, 1)
                    for dc in (-1, 0, 1)
                    if (dr != 0 or dc != 0)
                    and 0 <= r + dr < height
                    and 0 <= c + dc < width
                    and (r + dr, c + dc) in mines
                )
                chars.append(str(count))
            else:
                chars.append("?")
        rows.append("".join(chars))
    return rows


def _rect(r0: int, r1: int, c0: int, c1: int) -> set[tuple[int, int]]:
    return {(r, c) for r in range(r0, r1 + 1) for c in range(c0, c1 + 1)}


def _write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


VI_DESCRIPTIONS = {
    "bench_01_4x4_local_easy.json": "Bảng 4×4: luật cục bộ suy ra 2 ô SAFE, DPLL suy ra 3 ô SAFE; không suy ra toàn bộ biên.",
    "bench_02_4x4_sat_only_121.json": "Mẫu 1-2-1 cổ điển: luật cục bộ bỏ sót; DPLL chứng minh (3,0)=MINE, (3,1)=SAFE, (3,2)=MINE.",
    "bench_03_4x4_unsat_indirect.json": "Không ô nào vi phạm cục bộ, nhưng tổ hợp (1,0)=1, (1,1)=2, (1,2)=0 vô nghiệm.",
    "bench_04_5x5_ambiguous_unknown.json": "Bảng 5×5 có SAFE, MINE và UNKNOWN thật; cả hai giá trị đều có mô hình.",
    "bench_05_5x5_total_mines_deduction.json": "T=2; luật cục bộ không suy ra được, DPLL dùng tổng mìn suy ra 17 SAFE.",
    "bench_06_5x5_sat_only_1221.json": "Mẫu 1-2-2-1 thực sự chỉ SAT: luật cục bộ chỉ ra (1,4)=SAFE; DPLL ra 4 SAFE + 2 MINE.",
    "bench_07_6x6_mixed_flags.json": "Bảng 6×6 có cờ F hợp lệ; kiểm tra trừ cờ và biên.",
    "bench_08_6x6_with_total_mines.json": "T=5; bộ đếm tuần tự; DPLL ra 5 SAFE + 4 MINE; luật cục bộ ra 0.",
    "bench_09_7x7_sat_frontier.json": "Biên 7×7 nhiều ô số; so sánh DPLL và luật cục bộ.",
    "bench_10_7x7_unsat_total_mines.json": "T=2 mâu thuẫn toàn cục; DPLL/quay lui UNSAT, cổng luật cục bộ cũng UNSAT.",
    "bench_11_8x8_mixed_no_T.json": "8×8 không T, có ô biệt lập; DPLL 6/2/33, luật cục bộ 5/2/34.",
    "bench_12_8x8_with_T.json": "8×8 T=9; DPLL hết thời gian 30 s, quay lui giải 8/3/22.",
    "bench_13_10x10_frontier_no_T.json": "10×10 không T, 52 UNKNOWN; DPLL 9/5/52.",
    "bench_14_10x10_with_T_flags.json": "10×10 T=12, 2 cờ; DPLL và quay lui TIMEOUT; luật cục bộ 9/2/43 nhưng không đầy đủ.",
    "bench_15_4x4_contradictory_flag.json": "Cờ F kề ô 0: KB vô nghiệm; không phân loại ô.",
    "bench_16_4x4_zero_total_mines.json": "T=0 nhưng ô số 1 cần mìn: KB vô nghiệm; cổng luật cục bộ dừng.",
    "invalid_board.json": "Bảng sai ký tự X và không chữ nhật; đầu vào không hợp lệ.",
}


def generate_all_benchmarks(tests_dir: Path = Path("tests")) -> list[Path]:
    created: list[Path] = []

    def add_case(filename: str, payload: dict) -> None:
        payload = dict(payload)
        payload.setdefault("description_vi", VI_DESCRIPTIONS.get(filename, payload.get("description", "")))
        p = tests_dir / filename
        _write_json(p, payload)
        created.append(p)

    # 1. 4x4 local-partial board (with a flag, no T)
    mines_1 = {(0, 3), (3, 0), (3, 3)}
    opened_1 = _rect(0, 2, 0, 2)
    add_case(
        "bench_01_4x4_local_easy.json",
        {
            "name": "bench_01_4x4_local_easy",
            "category": "local_partial",
            "source": "Synthetic ground-truth 4x4 board (3 mines)",
            "description": (
                "4x4 board where local rules infer 2 SAFE cells and DPLL infers 3 SAFE cells; "
                "neither deduces every frontier cell."
            ),
            "board": _build_board_from_ground_truth(4, 4, mines_1, opened_1, flagged={(0, 3)}),
        },
    )

    # 2. 4x4 SAT-only 1-2-1 pattern (Local rules infers 0, SAT infers SAFE/MINE)
    # Row 0-1 opened, row 2 has clues forming 1-2-1 along (2,0)-(2,2), mines at (3,0) and (3,2)
    mines_2 = {(3, 0), (3, 2)}
    opened_2 = _rect(0, 2, 0, 2) | {(0, 3), (1, 3)}
    add_case(
        "bench_02_4x4_sat_only_121.json",
        {
            "name": "bench_02_4x4_sat_only_121",
            "category": "sat_only_pattern",
            "source": "Classic Minesweeper 1-2-1 pattern embedded in 4x4 board",
            "description": "Local rules fail to deduce the 1-2-1 frontier; DPLL proves (3,0)=MINE, (3,1)=SAFE, (3,2)=MINE.",
            "board": [
                "0000",
                "0000",
                "121?",
                "????",
            ],
        },
    )

    # 3. 4x4 indirect UNSAT (contradiction across multiple clues)
    add_case(
        "bench_03_4x4_unsat_indirect.json",
        {
            "name": "bench_03_4x4_unsat_indirect",
            "category": "unsat_indirect",
            "source": "Synthetic 4x4 contradictory frontier",
            "description": "No single cell violates its neighbor count, but combining clues (1,0)=1, (1,1)=2, (1,2)=0 is UNSAT.",
            "board": [
                "0000",
                "1200",
                "????",
                "????",
            ],
        },
    )

    # 4. 5x5 ambiguous mix (SAFE, MINE, UNKNOWN, no T)
    mines_4 = {(0, 4), (2, 3), (4, 1), (4, 4)}
    opened_4 = _rect(0, 2, 0, 2) | {(3, 0), (3, 1)}
    add_case(
        "bench_04_5x5_ambiguous_unknown.json",
        {
            "name": "bench_04_5x5_ambiguous_unknown",
            "category": "mixed_unknown",
            "source": "Synthetic ground-truth 5x5 board (4 mines)",
            "description": "5x5 board containing provably SAFE, provably MINE, and genuinely UNKNOWN cells.",
            "board": _build_board_from_ground_truth(5, 5, mines_4, opened_4),
        },
    )

    # 5. 5x5 global total_mines deduction (T unlocks SAFE cells beyond local clues)
    mines_5 = {(1, 2), (2, 1)}
    opened_5 = {(0, 0), (0, 1), (1, 0), (1, 1)}
    add_case(
        "bench_05_5x5_total_mines_deduction.json",
        {
            "name": "bench_05_5x5_total_mines_deduction",
            "category": "global_total_mines",
            "source": "Synthetic ground-truth 5x5 board with total_mines=2",
            "description": "Local clue (1,1)=2 accounts for all 2 mines on the board; global T proves all non-adjacent cells SAFE.",
            "board": _build_board_from_ground_truth(5, 5, mines_5, opened_5),
            "total_mines": 2,
        },
    )

    # 6. 5x5 SAT-only 1-2-2-1 pattern; the row-1 right end has no 0 clue.
    add_case(
        "bench_06_5x5_sat_only_1221.json",
        {
            "name": "bench_06_5x5_sat_only_1221",
            "category": "sat_only_pattern",
            "source": "Classic Minesweeper 1-2-2-1 pattern embedded in 5x5 board",
            "description": (
                "1-2-2-1 frontier with a boundary 0; local rules infer only (1,4)=SAFE, "
                "while DPLL proves 4 SAFE + 2 MINE frontier cells."
            ),
            "board": [
                "00000",
                "1221?",
                "?????",
                "?????",
                "?????",
            ],
        },
    )

    # 7. 6x6 mixed with flags (no T)
    mines_7 = {(0, 5), (1, 4), (3, 2), (4, 4), (5, 0), (5, 5)}
    opened_7 = _rect(0, 2, 0, 3) | {(3, 0), (3, 1), (4, 0), (4, 1)}
    add_case(
        "bench_07_6x6_mixed_flags.json",
        {
            "name": "bench_07_6x6_mixed_flags",
            "category": "mixed_flags",
            "source": "Synthetic ground-truth 6x6 board (6 mines, 2 flagged)",
            "description": "6x6 board with verified flags F and mixed SAFE/MINE/UNKNOWN frontier.",
            "board": _build_board_from_ground_truth(
                6, 6, mines_7, opened_7, flagged={(1, 4), (3, 2)}
            ),
        },
    )

    # 8. 6x6 with total_mines T (Sequential Counter)
    mines_8 = {(0, 4), (2, 4), (4, 1), (4, 3), (5, 5)}
    opened_8 = _rect(0, 3, 0, 3)
    add_case(
        "bench_08_6x6_with_total_mines.json",
        {
            "name": "bench_08_6x6_with_total_mines",
            "category": "global_total_mines",
            "source": "Synthetic ground-truth 6x6 board (5 mines, total_mines=5)",
            "description": "6x6 board with total_mines=5 encoded via Sequential Counter.",
            "board": _build_board_from_ground_truth(6, 6, mines_8, opened_8),
            "total_mines": 5,
        },
    )

    # 9. 7x7 non-trivial SAT frontier (no T)
    mines_9 = {(1, 5), (2, 4), (3, 5), (4, 2), (5, 1), (5, 4), (6, 3), (6, 6)}
    opened_9 = _rect(0, 3, 0, 3) | {(0, 4), (4, 0), (4, 1)}
    add_case(
        "bench_09_7x7_sat_frontier.json",
        {
            "name": "bench_09_7x7_sat_frontier",
            "category": "sat_frontier",
            "source": "Synthetic ground-truth 7x7 board (8 mines)",
            "description": "7x7 board with multi-clue frontier showing DPLL efficiency vs Backtracking.",
            "board": _build_board_from_ground_truth(7, 7, mines_9, opened_9),
        },
    )

    # 10. 7x7 globally UNSAT due to total_mines T (locally SAT!)
    mines_10 = {(1, 5), (3, 5), (5, 1), (5, 3), (6, 5)}
    opened_10 = _rect(0, 4, 0, 4)
    add_case(
        "bench_10_7x7_unsat_total_mines.json",
        {
            "name": "bench_10_7x7_unsat_total_mines",
            "category": "unsat_global_T",
            "source": "Perturbed 7x7 board (local clues need >=4 mines, total_mines=2)",
            "description": "Locally satisfiable clues (local rules report SAT), but total_mines=2 makes global KB UNSAT.",
            "board": _build_board_from_ground_truth(7, 7, mines_10, opened_10),
            "total_mines": 2,
        },
    )

    # 11. 8x8 mixed without T (frontier + isolated unknowns)
    mines_11 = {
        (0, 6), (1, 5), (2, 7), (3, 4), (4, 6),
        (5, 2), (6, 1), (6, 4), (7, 0), (7, 7),
    }
    opened_11 = _rect(0, 4, 0, 3) | {(0, 4), (1, 4), (2, 4)}
    add_case(
        "bench_11_8x8_mixed_no_T.json",
        {
            "name": "bench_11_8x8_mixed_no_T",
            "category": "large_no_T",
            "source": "Synthetic ground-truth 8x8 board (10 mines, no total_mines)",
            "description": "8x8 board without total_mines testing frontier reasoning and isolated unknowns.",
            "board": _build_board_from_ground_truth(8, 8, mines_11, opened_11),
        },
    )

    # 12. 8x8 with total_mines T
    mines_12 = {
        (0, 7), (1, 6), (2, 5), (4, 6), (5, 5),
        (6, 2), (6, 4), (7, 1), (7, 6),
    }
    opened_12 = _rect(0, 5, 0, 4)
    add_case(
        "bench_12_8x8_with_T.json",
        {
            "name": "bench_12_8x8_with_T",
            "category": "large_with_T",
            "source": "Synthetic ground-truth 8x8 board (9 mines, total_mines=9)",
            "description": "8x8 board with total_mines=9 testing Sequential Counter vs Exhaustive Backtracking.",
            "board": _build_board_from_ground_truth(8, 8, mines_12, opened_12, flagged={(2, 5)}),
            "total_mines": 9,
        },
    )

    # 13. 10x10 frontier without T (includes 1-2-1 subpattern + isolated cells)
    mines_13 = {
        (0, 7), (1, 6), (2, 8), (3, 6), (4, 5), (4, 7),
        (6, 1), (6, 3), (7, 5), (8, 2), (8, 8), (9, 0), (9, 6),
    }
    opened_13 = _rect(0, 5, 0, 4) | {(0, 5), (1, 5), (2, 5), (6, 0)}
    add_case(
        "bench_13_10x10_frontier_no_T.json",
        {
            "name": "bench_13_10x10_frontier_no_T",
            "category": "scale_10x10_no_T",
            "source": "Synthetic ground-truth 10x10 board (13 mines, no total_mines)",
            "description": "10x10 board with large frontier and isolated region; compares DPLL, Backtracking, and Local Rules.",
            "board": _build_board_from_ground_truth(10, 10, mines_13, opened_13),
        },
    )

    # 14. 10x10 with total_mines T and flags (Sequential Counter scalability test)
    mines_14 = {
        (0, 8), (1, 7), (2, 9), (4, 7), (5, 8),
        (6, 6), (7, 2), (7, 4), (8, 1), (8, 7), (9, 3), (9, 9),
    }
    opened_14 = _rect(0, 6, 0, 5) | {(7, 0), (7, 1)}
    add_case(
        "bench_14_10x10_with_T_flags.json",
        {
            "name": "bench_14_10x10_with_T_flags",
            "category": "scale_10x10_with_T",
            "source": "Synthetic ground-truth 10x10 board (12 mines, 2 flagged, total_mines=12)",
            "description": "10x10 board with total_mines=12 and flags F; stresses Sequential Counter and shows Backtracking timeout.",
            "board": _build_board_from_ground_truth(
                10, 10, mines_14, opened_14, flagged={(1, 7), (6, 6)}
            ),
            "total_mines": 12,
        },
    )

    # 15. Contradictory flag: a verified flag is adjacent to an opened 0.
    add_case(
        "bench_15_4x4_contradictory_flag.json",
        {
            "name": "bench_15_4x4_contradictory_flag",
            "category": "unsat_contradictory_flag",
            "source": "Synthetic 4x4 board with flag adjacent to a 0 clue",
            "description": "Flag F at (0,1) contradicts opened 0 at (0,0); full KB is UNSAT.",
            "board": ["0F??", "????", "????", "????"],
        },
    )

    # 16. T=0 with a clue that requires a mine: full KB is UNSAT, local gate must stop.
    add_case(
        "bench_16_4x4_zero_total_mines.json",
        {
            "name": "bench_16_4x4_zero_total_mines",
            "category": "unsat_zero_total",
            "source": "Synthetic 4x4 board with opened 1 and total_mines=0",
            "description": "total_mines=0 contradicts opened 1; full KB is UNSAT and local rules must not claim a mine.",
            "board": ["1???", "????", "????", "????"],
            "total_mines": 0,
        },
    )

    # 17. Invalid input test case (for INVALID status verification)
    add_case(
        "invalid_board.json",
        {
            "name": "invalid_board",
            "category": "invalid_input",
            "description": "Malformed board with invalid character 'X' and ragged row lengths.",
            "board": ["01X", "??"],
            "total_mines": -1,
        },
    )

    return created


if __name__ == "__main__":
    files = generate_all_benchmarks()
    print(f"Generated {len(files)} test files in tests/.")
