import argparse
import sys
from pathlib import Path
from .lints import lint_result
from .render import render_env_example, render_json
from .scanner import scan_path


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="envscout", description="Extract environment variable contracts from a codebase.")
    parser.add_argument("path", nargs="?", default=".")
    parser.add_argument("--json", action="store_true", help="print JSON inventory")
    parser.add_argument("--example", metavar="FILE", help="write .env.example output to FILE")
    parser.add_argument("--fail-on-warnings", action="store_true", help="exit non-zero when lint warnings exist")
    args = parser.parse_args(argv)
    result = scan_path(args.path)
    warnings = lint_result(result)
    if args.json:
        print(render_json(result))
    else:
        example = render_env_example(result)
        if args.example:
            Path(args.example).write_text(example, encoding="utf-8")
        else:
            print(example, end="")
        for warning in warnings:
            print("warning: " + warning, file=sys.stderr)
    return 1 if args.fail_on_warnings and warnings else 0


if __name__ == "__main__":
    raise SystemExit(main())
