from __future__ import annotations

import argparse
from rich import print

from .config import load_config
from .pipeline import run_pipeline


def main():
    parser = argparse.ArgumentParser(prog="gps")
    sub = parser.add_subparsers(dest="cmd")

    run_p = sub.add_parser("run")
    run_p.add_argument("--config", default="config/settings.example.yaml")
    run_p.add_argument("--sample", action="store_true")

    args = parser.parse_args()
    if args.cmd == "run":
        config = load_config(args.config)
        result = run_pipeline(config, use_sample=args.sample)
        print(f"[green]done[/green] signals={result['signals']} report={result['report_path']}")
        return

    parser.print_help()


if __name__ == "__main__":
    main()
