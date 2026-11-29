import json
import os
from decimal import Decimal

import boto3
from boto3.dynamodb.conditions import Key

table = boto3.resource("dynamodb").Table(os.environ["TABLE_NAME"])


def _json_default(value):
    if isinstance(value, Decimal):
        return int(value) if value % 1 == 0 else float(value)
    raise TypeError(f"Cannot serialize {type(value)}")


def _response(status, body):
    return {
        "statusCode": status,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body, default=_json_default),
    }


def _get_section(section):
    items = table.query(KeyConditionExpression=Key("section").eq(section))["Items"]
    for item in items:
        item.pop("section")
        item.pop("item_id")
    return items


def _section_handler(section, single=False):
    items = _get_section(section)
    if not items:
        return _response(404, {"message": f"No data found for '{section}'"})
    return _response(200, items[0] if single else items)


def get_profile(event, context):
    return _section_handler("profile", single=True)


def get_experience(event, context):
    return _section_handler("experience")


def get_education(event, context):
    return _section_handler("education")


def get_skills(event, context):
    return _section_handler("skills")
