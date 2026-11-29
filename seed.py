import json
import sys
from decimal import Decimal

import boto3


def main(table_name):
    with open("resume.json") as f:
        resume = json.load(f, parse_float=Decimal)

    table = boto3.resource("dynamodb").Table(table_name)
    with table.batch_writer() as batch:
        for section, data in resume.items():
            entries = data if isinstance(data, list) else [data]
            for index, entry in enumerate(entries, start=1):
                batch.put_item(Item={"section": section, "item_id": f"{index:03d}", **entry})


if __name__ == "__main__":
    main(sys.argv[1])
