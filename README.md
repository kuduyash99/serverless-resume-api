# Serverless Resume API

A serverless REST API on AWS that serves resume data. Built with API Gateway, Lambda (Python 3.12), DynamoDB and AWS SAM. Requests need an API key and are throttled by a usage plan.

## Endpoints

| Method | Path | Returns |
|---|---|---|
| GET | /profile | Personal information |
| GET | /experience | Work experience |
| GET | /education | Education |
| GET | /skills | Skills |

## Deploy

    sam build
    sam deploy --guided
    python seed.py <TableName>

## Screenshots

CloudFormation stack:
![CloudFormation stack](screenshots/01-cloudformation-stack.png)

DynamoDB items:
![DynamoDB items](screenshots/02-dynamodb-items.png)

Lambda functions:
![Lambda functions](screenshots/03-lambda-functions.png)

API Gateway routes:
![API Gateway routes](screenshots/04-api-gateway-routes.png)

Usage plan:
![Usage plan](screenshots/05-usage-plan.png)

Successful requests with the API key:
![Requests with key](screenshots/06-curl-success.png)

Request without the key (403 Forbidden):
![Request without key](screenshots/07-curl-forbidden.png)