from __future__ import annotations

import argparse

from .workspace_cli import add_workspace_parser
from .interaction.cli import add_interaction_parser


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="recallforge",
        description="RecallForge — interactive adaptive learning and review from authorized course materials.",
    )
    sub = parser.add_subparsers(dest="command", required=True)
    add_workspace_parser(sub)
    add_interaction_parser(sub)
    return parser


def main(argv: list[str] | None = None) -> None:
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
