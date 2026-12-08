#!/usr/bin/env python
"""Write the data_manager_json output of the example Data Manager.

The Data Manager framework expects the primary output of the tool to be a
JSON document of the form::

    {"data_tables": {"<data_table_name>": [{"<column>": "<value>", ...}, ...]}}

Every dictionary inside the list becomes one line in the data table's .loc file.
The "path" value is interpreted relative to the extra_files_path of the output
dataset by the <move> element in data_manager_conf.xml.
"""

import argparse
import json


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--value", required=True, help="data table value column")
    parser.add_argument("--name", required=True, help="data table name column")
    parser.add_argument("--path", required=True, help="data table path column (relative to extra_files_path)")
    parser.add_argument("--output", required=True, help="data_manager_json output dataset")
    args = parser.parse_args()

    data_manager_dict = {
        "data_tables": {
            "example_data": [
                {
                    "value": args.value,
                    "name": args.name,
                    "path": args.path,
                }
            ]
        }
    }

    # The output dataset already exists when the tool runs: overwrite it.
    with open(args.output, "w") as output:
        json.dump(data_manager_dict, output, indent=2)
        output.write("\n")


if __name__ == "__main__":
    main()
