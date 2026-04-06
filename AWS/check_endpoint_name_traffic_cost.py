import boto3
from datetime import datetime, timedelta
import pytz
from tabulate import tabulate
import csv

# Constants (us-west-2 hourly pricing as of May 2025)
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
    'ml.p5.48xlarge': 113.07,
    'ml.p5en.48xlarge': 97.52,
    'ml.m5.large': 0.115,
    'ml.c6i.2xlarge': 0.408
}

# AWS Clients
sm_client = boto3.client('sagemaker')
cw_client = boto3.client('cloudwatch')

def list_endpoints():
    endpoints = []
    paginator = sm_client.get_paginator('list_endpoints')
    for page in paginator.paginate(SortBy='CreationTime', SortOrder='Descending'):
        endpoints.extend(page['Endpoints'])
    return [e for e in endpoints if e['EndpointStatus'] == 'InService']

def get_endpoint_config(endpoint_name):
    endpoint = sm_client.describe_endpoint(EndpointName=endpoint_name)
    config_name = endpoint['EndpointConfigName']
    config = sm_client.describe_endpoint_config(EndpointConfigName=config_name)
    return config['ProductionVariants'], endpoint['CreationTime'], endpoint['LastModifiedTime']

def get_invocation_count(endpoint_name, variant_name, days):
    end_time = datetime.now(pytz.UTC)
    start_time = end_time - timedelta(days=days)

    response = cw_client.get_metric_statistics(
        Namespace='AWS/SageMaker',
        MetricName='Invocations',
        Dimensions=[
            {'Name': 'EndpointName', 'Value': endpoint_name},
            {'Name': 'VariantName', 'Value': variant_name}
        ],
        StartTime=start_time,
        EndTime=end_time,
        Period=86400,
        Statistics=['Sum']
    )
    return sum(dp['Sum'] for dp in response['Datapoints'])

def analyze_models():
    endpoints = list_endpoints()
    report_data = []

    for ep in endpoints:
        ep_name = ep['EndpointName']
        try:
            variants, creation_time, last_modified_time = get_endpoint_config(ep_name)
        except Exception as e:
            print(f"⚠️ Skipping {ep_name} due to error: {e}")
            continue

        for v in variants:
            if 'InstanceType' not in v or 'ModelName' not in v:
                print(f"⚠️ Skipping variant in {ep_name} due to missing data: {v}")
                continue

            model_name = v['ModelName']
            instance_type = v['InstanceType']
            instance_count = v.get('InitialInstanceCount', 1)
            variant_name = v.get('VariantName', 'AllTraffic')

            invocations_7d = get_invocation_count(ep_name, variant_name, 7)
            invocations_30d = get_invocation_count(ep_name, variant_name, 30)

            hourly_rate = INSTANCE_PRICING.get(instance_type, 0.0)
            cost_7d = 24 * 7 * instance_count * hourly_rate
            cost_30d = 24 * 30 * instance_count * hourly_rate

            creation_str = creation_time.strftime("%Y-%m-%d %H:%M:%S %Z")
            last_modified_str = last_modified_time.strftime("%Y-%m-%d %H:%M:%S %Z")

            report_data.append([
                model_name,
                ep_name,
                variant_name,
                instance_type,
                instance_count,
                int(invocations_7d),
                int(invocations_30d),
                f"${cost_7d:.2f}",
                f"${cost_30d:.2f}",
                creation_str,
                last_modified_str
            ])

    return report_data

def save_txt(report_data, filename='sagemaker_active_models.txt'):
    headers = [
        "Model Name",
        "Endpoint",
        "Variant",
        "Instance Type",
        "Instance Count",
        "Invocations (7d)",
        "Invocations (30d)",
        "Estimated Cost (7d)",
        "Estimated Cost (30d)",
        "Created",
        "Last Updated"
    ]
    table = tabulate(report_data, headers=headers, tablefmt="github")
    with open(filename, "w") as f:
        f.write(table)

def save_csv(report_data, filename='sagemaker_active_models.csv'):
    headers = [
        "Model Name",
        "Endpoint",
        "Variant",
        "Instance Type",
        "Instance Count",
        "Invocations (7d)",
        "Invocations (30d)",
        "Estimated Cost (7d)",
        "Estimated Cost (30d)",
        "Created",
        "Last Updated"
    ]
    with open(filename, mode='w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(report_data)

if __name__ == "__main__":
    data = analyze_models()
    save_txt(data)
    save_csv(data)
    print("✅ Reports saved as 'sagemaker_active_models.txt' and 'sagemaker_active_models.csv'")

