import argparse
import pathlib

"""
Discover Server Tools, Prompts, and Resources.

To add a CLI to  MCP client, we’ll use the argparse module.
argparse module is part of the Python standard library and provides a quick way to create user-friendly CLIs with arguments, options, subcommands, and more.

"""


def parse_args():
    """Parse command line arguments and return parsed args."""
    parser = argparse.ArgumentParser(description="A minimal MCP client")
    parser.add_argument(
        "server_path",
        type=pathlib.Path,
        help="path to the MCP server script",
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--members",
        action="store_true",
        help="list the MCP server's tools, prompts, and resources",
    )
    group.add_argument( # The --chat option will trigger a minimal chat interface on the command line.
        "--chat",
        action="store_true",
        help="start an AI-powered chat with MCP server integration",
    )

    return parser.parse_args()