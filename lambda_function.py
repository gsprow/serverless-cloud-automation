import boto3
import json
from datetime import datetime

ec2 = boto3.client("ec2")


def lambda_handler(event, context):

    print("\n========== Serverless Cloud Automation ==========\n")

    response = ec2.describe_instances()

    instances = []

    for reservation in response["Reservations"]:
        for instance in reservation["Instances"]:

            name = "Unnamed"

            if "Tags" in instance:
                for tag in instance["Tags"]:
                    if tag["Key"] == "Name":
                        name = tag["Value"]

            info = {
                "Name": name,
                "InstanceId": instance["InstanceId"],
                "State": instance["State"]["Name"],
                "InstanceType": instance["InstanceType"],
                "AvailabilityZone": instance["Placement"]["AvailabilityZone"],
                "PublicIP": instance.get("PublicIpAddress", "None")
            }

            instances.append(info)

    print(f"Timestamp: {datetime.utcnow()}")
    print(f"Instances Found: {len(instances)}\n")

    for instance in instances:

        print("---------------------------------------")
        print(f"Name: {instance['Name']}")
        print(f"Instance ID: {instance['InstanceId']}")
        print(f"State: {instance['State']}")
        print(f"Type: {instance['InstanceType']}")
        print(f"Availability Zone: {instance['AvailabilityZone']}")
        print(f"Public IP: {instance['PublicIP']}")
        print("---------------------------------------\n")

    print("Automation completed successfully.")

    return {
        "statusCode": 200,
        "body": json.dumps(instances)
    }