import boto3
import csv
from datetime import datetime, timezone
import os
from urllib.parse import urlparse

# Instance pricing (us-west-2)
INSTANCE_PRICING = {
    'ml.g5.xlarge': 1.408,
    'ml.g5.2xlarge': 1.515,
    'ml.g5.4xlarge': 2.03,
    'ml.g5.12xlarge': 7.09,
    'ml.g5.48xlarge': 20.36,
    'ml.g6.xlarge': 1.1267,
    'ml.g6.2xlarge': 1.222,
    'ml.g6.12xlarge': 5.752,
    'ml.g6e.xlarge': 2.6054,
    'ml.g6e.12xlarge': 13.1158,
    'ml.g6e.16xlarge': 9.4715,
    'ml.g6e.24xlarge': 18.832,
    'ml.p4d.24xlarge': 37.688,
    'ml.p4de.24xlarge': 47.111,
    'ml.c5.2xlarge': 0.408,
    'ml.c5.4xlarge': 0.816,
}

# Boto3 clients
sm_client = boto3.client('sagemaker')
s3_client = boto3.client('s3')

def delete_model_artifact(s3_uri):
    try:
        parsed = urlparse(s3_uri)
        bucket = parsed.netloc
        key = parsed.path.lstrip('/')
        print(f"🗑️  Deleting model artifact: s3://{bucket}/{key}")
        s3_client.delete_object(Bucket=bucket, Key=key)
    except Exception as e:
        print(f"⚠️  Failed to delete model artifact {s3_uri}: {e}")

def process_endpoint(endpoint_name):
    try:
        ep = sm_client.describe_endpoint(EndpointName=endpoint_name)
        if ep['EndpointStatus'] != 'InService':
            print(f"⚠️  Skipping {endpoint_name}: Not in service")
            return []

        config_name = ep['EndpointConfigName']
        created_time = ep['CreationTime'].replace(tzinfo=timezone.utc)
        updated_time = ep['LastModifiedTime'].replace(tzinfo=timezone.utc)
        now = datetime.now(timezone.utc)

        variants = sm_client.describe_endpoint_config(EndpointConfigName=config_name)['ProductionVariants']
        rows = []

        for variant in variants:
            instance_type = variant['InstanceType']
            model_name = variant['ModelName']
            count = variant['InitialInstanceCount']

            try:
                model = sm_client.describe_model(ModelName=model_name)
                model_artifact = model['PrimaryContainer']['ModelDataUrl']
            except sm_client.exceptions.ClientError as e:
                if 'Could not find model' in str(e) or 'does not exist' in str(e):
                    print(f"⚠️  Model {model_name} does not exist. Skipping.")
                    continue
                else:
                    raise

            hourly_rate = INSTANCE_PRICING.get(instance_type, 0.0)
            running_time = now - created_time
            running_hours = running_time.total_seconds() / 3600
            cost = count * hourly_rate * running_hours
            deleted_at = now.strftime('%Y-%m-%d %H:%M:%S')

            rows.append([
                model_name,
                endpoint_name,
                instance_type,
                count,
                str(running_time).split('.')[0],
                f"${cost:.2f}",
                created_time.strftime('%Y-%m-%d %H:%M:%S'),
                updated_time.strftime('%Y-%m-%d %H:%M:%S'),
                deleted_at
            ])

            print(f"\n🔻 Deleting resources for endpoint: {endpoint_name}")
            print(f"🗑️  Deleting endpoint: {endpoint_name}")
            sm_client.delete_endpoint(EndpointName=endpoint_name)

            print(f"🗑️  Deleting endpoint config: {config_name}")
            sm_client.delete_endpoint_config(EndpointConfigName=config_name)

            print(f"🗑️  Deleting model: {model_name}")
            sm_client.delete_model(ModelName=model_name)

            delete_model_artifact(model_artifact)

        return rows

    except Exception as e:
        print(f"❌ Error processing {endpoint_name}: {e}")
        return []

def main(input_file):
    all_data = []
    with open(input_file, 'r') as f:
        for line in f:
            endpoint = line.strip()
            if endpoint:
                data = process_endpoint(endpoint)
                all_data.extend(data)

    headers = [
        "Model Name",
        "Endpoint",
        "Instance Type",
        "Instance Count",
        "Uptime",
        "Cost",
        "Created",
        "Last Modified",
        "Deleted At"
    ]

    file_exists = os.path.isfile('deleted_endpoints_report.csv')
    with open('deleted_endpoints_report.csv', 'a', newline='') as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(headers)
        writer.writerows(all_data)

    print("\n✅ Report updated: 'deleted_endpoints_report.csv'")

if __name__ == "__main__":
    import sys
    if len(sys.argv) != 2:
        print("Usage: python delete_sagemaker_resources.py <endpoint_list_file.txt>")
    else:
        main(sys.argv[1])

