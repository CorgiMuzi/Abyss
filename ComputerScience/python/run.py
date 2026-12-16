"""코딩 테스트 풀이 실행기.

사용법:
    python run.py <문제 폴더> <io|func>

    예) python run.py SWEA/1218 io
        python run.py programmers/42895 func

모드 (자동 판별 없음, 반드시 지정):
    io    표준 입출력 문제 (SWEA, 백준 등)
          문제 폴더의 input.txt/output.txt 쌍과 *.in/*.out 쌍을 모두 실행한다.
          solution.py 에 입력을 표준 입력으로 넣고, 출력을 기대값과 줄 단위로 비교한다.
          (각 줄 끝 공백과 마지막 빈 줄은 무시)
    func  함수 구현 문제 (프로그래머스 등)
          solution.py 의 TESTS = [((인자, ...), 기대값), ...] 로
          solution(*인자) 를 호출해 반환값을 비교한다.

필요한 테스트 데이터가 없으면 PASS 가 아니라 에러로 종료한다.
종료 코드: 0 = 모두 통과, 1 = 실패 있음, 2 = 사용법/데이터 오류
"""

import copy
import io
import os
import runpy
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TIMEOUT_SEC = 10
MAX_DIFF_LINES = 10


def fail(msg: str) -> "NoReturn":
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(2)


def normalize(text: str) -> list[str]:
    lines = [line.rstrip() for line in text.replace("\r\n", "\n").split("\n")]
    while lines and lines[-1] == "":
        lines.pop()
    return lines


def collect_io_cases(problem: Path) -> list[tuple[str, Path, Path]]:
    cases = []
    inp, out = problem / "input.txt", problem / "output.txt"
    if inp.exists() or out.exists():
        if not (inp.exists() and out.exists()):
            fail("input.txt 와 output.txt 는 함께 있어야 합니다")
        cases.append(("input.txt", inp, out))
    for inp in sorted(problem.glob("*.in"), key=lambda p: (len(p.stem), p.stem)):
        out = inp.with_suffix(".out")
        if not out.exists():
            fail(f"{inp.name} 에 대응하는 {out.name} 이 없습니다")
        cases.append((inp.name, inp, out))
    for out in problem.glob("*.out"):
        if not out.with_suffix(".in").exists():
            fail(f"{out.name} 에 대응하는 {out.with_suffix('.in').name} 이 없습니다")
    return cases


def run_io(problem: Path, solution: Path) -> tuple[int, int]:
    cases = collect_io_cases(problem)
    if not cases:
        fail(f"{problem} 에 input.txt/output.txt 나 *.in/*.out 이 없습니다")

    env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONDONTWRITEBYTECODE="1")
    passed = 0
    for name, inp, out in cases:
        start = time.perf_counter()
        try:
            res = subprocess.run(
                [sys.executable, str(solution)],
                input=inp.read_text(encoding="utf-8"),
                capture_output=True, text=True, encoding="utf-8",
                timeout=TIMEOUT_SEC, env=env, cwd=problem,
            )
        except subprocess.TimeoutExpired:
            print(f"[TIME] {name}: {TIMEOUT_SEC}초 초과")
            continue
        elapsed = (time.perf_counter() - start) * 1000

        if res.returncode != 0:
            print(f"[ERR ] {name}: 종료 코드 {res.returncode}")
            print(res.stderr.rstrip())
            continue

        got = normalize(res.stdout)
        exp = normalize(out.read_text(encoding="utf-8"))
        if got == exp:
            passed += 1
            print(f"[PASS] {name} ({elapsed:.0f} ms)")
            continue

        print(f"[FAIL] {name} ({elapsed:.0f} ms)")
        shown = 0
        for i in range(max(len(got), len(exp))):
            g = got[i] if i < len(got) else "<없음>"
            e = exp[i] if i < len(exp) else "<없음>"
            if g != e:
                print(f"    line {i + 1}: expected {e!r}, got {g!r}")
                shown += 1
                if shown >= MAX_DIFF_LINES:
                    print("    ...")
                    break
        if res.stderr:
            print(res.stderr.rstrip())
    return passed, len(cases)


def run_func(problem: Path, solution: Path) -> tuple[int, int]:
    sys.path.insert(0, str(problem))
    sys.dont_write_bytecode = True
    # 파일을 불러올 때 input() 이 있으면 터미널에서 멈추지 않도록 빈 입력을 준다
    real_stdin, sys.stdin = sys.stdin, io.StringIO("")
    try:
        module = runpy.run_path(str(solution), run_name="__solution__")
    except Exception as e:  # noqa: BLE001
        fail(f"{solution.name} 을 불러오는 중 {type(e).__name__}: {e}\n"
             "       (표준 입력을 읽는 io 문제라면 모드를 io 로 지정하세요)")
    finally:
        sys.stdin = real_stdin
    func = module.get("solution")
    tests = module.get("TESTS")
    if not callable(func):
        fail(f"{solution} 에 solution 함수가 없습니다")
    if not tests:
        fail(f"{solution} 에 TESTS 가 없거나 비어 있습니다")

    passed = 0
    for i, case in enumerate(tests, 1):
        if not (isinstance(case, tuple) and len(case) == 2 and isinstance(case[0], tuple)):
            fail(f"TESTS[{i - 1}] 형식 오류: ((인자, ...), 기대값) 이어야 합니다 "
                 "(인자가 하나면 (x,) 처럼 쉼표 필요)")
        args, expected = case
        start = time.perf_counter()
        try:
            got = func(*copy.deepcopy(args))
        except Exception as e:  # noqa: BLE001
            print(f"[ERR ] #{i} {args!r}: {type(e).__name__}: {e}")
            continue
        elapsed = (time.perf_counter() - start) * 1000
        if got == expected:
            passed += 1
            print(f"[PASS] #{i} ({elapsed:.0f} ms)")
        else:
            print(f"[FAIL] #{i} ({elapsed:.0f} ms)")
            print(f"    args    : {args!r}")
            print(f"    expected: {expected!r}")
            print(f"    got     : {got!r}")
    return passed, len(tests)


def main() -> None:
    if len(sys.argv) != 3 or sys.argv[2] not in ("io", "func"):
        print(__doc__, file=sys.stderr)
        sys.exit(2)

    arg = Path(sys.argv[1])
    problem = arg if arg.is_absolute() or arg.exists() and not (ROOT / arg).exists() else ROOT / arg
    problem = problem.resolve()
    solution = problem / "solution.py"
    if not solution.exists():
        fail(f"{solution} 이 없습니다")

    mode = sys.argv[2]
    passed, total = (run_io if mode == "io" else run_func)(problem, solution)
    print(f"{mode}: {passed}/{total} {'PASS' if passed == total else 'FAIL'}")
    sys.exit(0 if passed == total else 1)


if __name__ == "__main__":
    main()
