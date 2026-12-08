#!/usr/bin/env python
"""Write a report describing the consumed data table record."""

import argparse


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--value", required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument("--path", required=True)
    parser.add_argument("--report", required=True)
    args = parser.parse_args()

    with open(args.report, "w") as report:
        report.write(f"value: {args.value}\n")
        report.write(f"name: {args.name}\n")
        report.write(f"path: {args.path}\n")


if __name__ == "__main__":
    main()
