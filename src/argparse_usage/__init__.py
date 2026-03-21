"""Generate usage specs from Python argparse.ArgumentParser."""

import argparse

from argparse_usage._argparse import _generate_spec


def generate(
    parser: argparse.ArgumentParser,
    name: str | None = None,
    version: str | None = None,
    author: str | None = None,
    bin_name: str | None = None,
) -> str:
    """Generate a usage spec KDL string from an ArgumentParser.

    Args:
        parser: The ArgumentParser instance to convert.
        name: The friendly name for the CLI.
        version: The version of the CLI.
        author: The author of the CLI.
        bin_name: The binary name.

    Returns:
        A KDL-formatted usage spec string.
    """
    spec = _generate_spec(
        parser=parser, name=name, version=version, author=author, bin_name=bin_name
    )
    return spec.to_kdl(generated_by="argparse-usage")


__all__ = ["generate"]
