import boto3
from datetime import datetime, timezone, timedelta
import pytz

sm_client = boto3.client('sagemaker')
cw_client = boto3.client('cloudwatch')


def list_failed_endpoints():
    endpoints = []
    paginator = sm_client.get_paginator('list_endpoints')
    for page in paginator.paginate(SortBy='CreationTime', SortOrder='Descending'):
        endpoints.extend(page['Endpoints'])
    return [e for e in endpoints if e['EndpointStatus'] == 'Failed']


def get_endpoint_config(endpoint_name):
    endpoint = sm_client.describe_endpoint(EndpointName=endpoint_name)
    config_name = endpoint['EndpointConfigName']
    config = sm_client.describe_endpoint_config(EndpointConfigName=config_name)
    return config['ProductionVariants'], endpoint['CreationTime'], endpoint['LastModifiedTime']


def get_total_invocations(endpoint_name, variant_name='AllTraffic'):
    now = datetime.now(pytz.UTC)
    start_time = now - timedelta(days=60)

    try:
        response = cw_client.get_metric_statistics(
            Namespace='AWS/SageMaker',
            MetricName='Invocations',
            Dimensions=[
                {'Name': 'EndpointName', 'Value': endpoint_name},
                {'Name': 'VariantName', 'Value': variant_name}
            ],
            StartTime=start_time,
            EndTime=now,
            Period=86400,  # 1 data point per day
            Statistics=['Sum']
        )
        return int(sum(dp['Sum'] for dp in response['Datapoints']))
    except Exception as e:
        print(f"⚠️ Failed to get invocations for {endpoint_name}: {e}")
        return -1


def delete_endpoint(endpoint_name):
    try:
        sm_client.delete_endpoint(EndpointName=endpoint_name)
        print(f"✅ Deleted endpoint: {endpoint_name}")
    except Exception as e:
        print(f"❌ Failed to delete {endpoint_name}: {e}")


def main():
    failed_endpoints = list_failed_endpoints()
    print(f"\n🔎 Found {len(failed_endpoints)} failed endpoint(s).")

    for ep in failed_endpoints:
        ep_name = ep['EndpointName']
        try:
            variants, created_on, last_modified_on = get_endpoint_config(ep_name)
            instance_type = variants[0].get('InstanceType', 'Unknown') if variants else 'Unknown'
            variant_name = variants[0].get('VariantName', 'AllTraffic') if variants else 'AllTraffic'
            now = datetime.now(timezone.utc)
            days_old = (now - created_on).days

            total_invocations = get_total_invocations(ep_name, variant_name)

            print(f"\n📝 Endpoint: {ep_name}")
            print(f"    Created On      : {created_on.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"    Last Modified On: {last_modified_on.strftime('%Y-%m-%d %H:%M:%S')}")
            print(f"    Instance Type   : {instance_type}")
            print(f"    Days Since Created: {days_old} days")
            print(f"    Invocations (last 60 days): {total_invocations if total_invocations >= 0 else 'Unavailable'}")

            confirm = input("❓ Delete this failed endpoint? (y/n): ").strip().lower()
            if confirm == 'y':
                delete_endpoint(ep_name)
            else:
                print(f"⏭️ Skipped deletion of {ep_name}")
        except Exception as e:
            print(f"⚠️ Failed to process {ep_name}: {e}")


if __name__ == "__main__":
    main()

