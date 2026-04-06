import boto3

def check_endpoint_status(endpoint_name):
    sm_client = boto3.client('sagemaker')  # Fix: client not client3

    try:
        response = sm_client.describe_endpoint(EndpointName=endpoint_name)
        status = response['EndpointStatus']
        print(f"\n🔎 Endpoint '{endpoint_name}' status: {status}")
        return status

    except sm_client.exceptions.ClientError as e:
        print(f"❗ Error checking endpoint: {e}")
        return None

if __name__ == "__main__":
    endpoint_name = input("Enter your SageMaker endpoint name: ").strip()  # Fix: strip, not strp
    if endpoint_name:
        check_endpoint_status(endpoint_name)
    else:
        print("⚠️ Endpoint name cannot be empty.")