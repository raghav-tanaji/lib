import boto3
import csv
import sys
from datetime import datetime, timezone, timedelta
import os

# Constants
INSTANCE_PRICING = {
    'ml.g5.xlarge': 1.408,
    'ml.g5.2xlarge': 1.515,
    'ml.g5.4xlarge': 2.03,
    'ml.g5.12xlarge': 7.09,
    'ml.g5.48xlarge': 20.36,
    'ml.p4d.24xlarge': 37.688,
    'ml.p4de.24xlarge': 47.111,
    'ml.c5.2xlarge': 0.408,
    'ml.c5.4xlarge': 0.816,
    # Add more if needed
}

# AWS clients
sm = boto3.client('sagemaker')

def read_endpoint_names(filename):
    with open(filename, 'r') as f:
        return [line.strip() for line in f.readlines() if line.strip()]

def get_endpoint_details(endpoint_name):
    try:
        return sm.describe_endpoint(EndpointName=endpoint_name)
    except sm.exceptions.ClientError:
        return None

def get_config(endpoint_config_name):
    try:
        return sm.describe_endpoint_config(EndpointConfigName=endpoint_config_name)
    except sm.exceptions.ClientError:
        return None

def get_model_details(model_name):
    try:
        return sm.describe_model(ModelName=model_name)
    except sm.exceptions.ClientError:
        return None

def delete_endpoint(endpoint_name):
    try:
        sm.delete_endpoint(EndpointName=endpoint_name)
        print(f"✅ Deleted endpoint: {endpoint_name}")
    except Exception as e:
        print(f"❌ Error deleting endpoint {endpoint_name}: {e}")

def delete_endpoint_config(config_name):
    try:
        sm.delete_endpoint_config(EndpointConfigName=config_name)
        print(f"✅ Deleted endpoint config: {config_name}")
    except Exception as e:
        print(f"❌ Error deleting endpoint config {config_name}: {e}")

def delete_model(model_name):
    try:
        sm.delete_model(ModelName=model_name)
        print(f"✅ Deleted model: {model_name}")
    except Exception as e:
        print(f"❌ Error deleting model {model_name}: {e}")

def calculate_runtime_hours(created_time):
    now = datetime.now(timezone.utc)
    delta = now - created_time
    return delta.total_seconds() / 3600

def main(filename):
    endpoints = read_endpoint_names(filename)
    report = []
    now_utc = datetime.now(timezone.utc)

    for ep in endpoints:
        details = get_endpoint_details(ep)
        if not details:
            print(f"❌ Error processing {ep}: Endpoint not found.")
            continue

        created_time = details['CreationTime']
        status = details['EndpointStatus']
        config_name = details['EndpointConfigName']

        endpoint_config = get_config(config_name)
        if not endpoint_config:
            continue

        for variant in endpoint_config['ProductionVariants']:
            model_name = variant['ModelName']
            instance_type = variant['InstanceType']
            instance_count = variant['InitialInstanceCount']

            model_details = get_model_details(model_name)
            if not model_details:
                print(f"⚠️ Skipping non-existent model: {model_name}")
                continue

            hours_up = calculate_runtime_hours(created_time)
            hourly_rate = INSTANCE_PRICING.get(instance_type, 0)
            cost = hourly_rate * instance_count * hours_up
            deletion_time = now_utc.strftime('%Y-%m-%d %H:%M:%S')

            report.append([
                ep,
                model_name,
                instance_type,
                instance_count,
                f"{created_time:%Y-%m-%d %H:%M:%S}",
                f"{hours_up:.2f}",
                f"${cost:,.2f}",
                deletion_time
            ])

            # Delete resources
            delete_endpoint(ep)
            delete_endpoint_config(config_name)
            delete_model(model_name)

    # Save CSV
    csv_file = 'deleted_endpoints_report.csv'
    write_headers = not os.path.exists(csv_file)

    with open(csv_file, 'a', newline='') as f:
        writer = csv.writer(f)
        if write_headers:
            writer.writerow([
                'Endpoint',
                'Model',
                'Instance Type',
                'Instance Count',
                'Created Time',
                'Hours Up',
                'Estimated Cost Saved',
                'Deleted At'
            ])
        writer.writerows(report)

    print(f"✅ Report appended to '{csv_file}'")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python3 delete_endpoint_and_artifacts.py <filename>")
        sys.exit(1)
    main(sys.argv[1])

