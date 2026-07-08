# Serverless Cloud Automation

## Overview

This project demonstrates a serverless AWS automation solution built using AWS Lambda, Amazon EventBridge, Amazon EC2, and Amazon CloudWatch.

A scheduled EventBridge rule invokes a Python Lambda function that automatically retrieves information about running EC2 instances and records the results in CloudWatch Logs.

This project demonstrates event-driven architecture, infrastructure monitoring, and AWS automation using serverless technologies.

---

## AWS Services Used

- AWS Lambda
- Amazon EC2
- Amazon EventBridge
- Amazon CloudWatch Logs
- AWS IAM
- Python (Boto3)

---

## Project Workflow

1. EventBridge triggers the Lambda function on a schedule.
2. Lambda executes Python code.
3. Lambda queries Amazon EC2 using the AWS SDK (Boto3).
4. Instance information is collected.
5. Results are written to Amazon CloudWatch Logs.

---

## Features

- Scheduled serverless automation
- Event-driven architecture
- EC2 infrastructure monitoring
- CloudWatch logging
- IAM least-privilege permissions
- Python automation with Boto3

---

## Example Output

```text
========== Serverless Cloud Automation ==========

Name: Development-Server-1
State: running
Type: t3.micro
Availability Zone: us-east-2a
Public IP: 13.xxx.xxx.xxx

----------------------------------------

Name: Development-Server-2
State: running
Type: t3.micro
Availability Zone: us-east-2a
Public IP: 18.xxx.xxx.xxx

Automation completed successfully.
```

---

## Repository Structure

```text
serverless-cloud-automation/
│
├── lambda_function.py
├── README.md
├── architecture/
│   └── architecture-diagram.png
└── screenshots/
    ├── lambda-overview.png
    ├── lambda-code.png
    ├── eventbridge-trigger.png
    ├── ec2-instances.png
    ├── cloudwatch-results.png
    └── iam-role.png
```

---

## Skills Demonstrated

- Serverless Computing
- AWS Lambda
- Amazon EC2
- EventBridge
- CloudWatch
- IAM
- Python
- Infrastructure Automation
- AWS SDK (Boto3)

---

## Author

**Griffin Sprow**

GitHub: https://github.com/gsprow
