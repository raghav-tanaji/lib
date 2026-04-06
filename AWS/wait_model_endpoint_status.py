import boto3
import time

from check_model_endpoint_status import check_endpoint_status


def wait_for_endpoint(endpoint_name, check_interval=30):
    print(f"🚀 Watching status for endpoint: {endpoint_name}")

    while True:
        status = check_endpoint_status(endpoint_name)

        if status is None:
            print("⚠️ Unable to fetch status. Retrying in 30 seconds...")
        elif status == "InService":
            print(f"✅ Endpoint '{endpoint_name}' is now InService and ready!")
            break
        elif status == "Failed":
            print(f"❌ Endpoint '{endpoint_name}' failed to deploy!")
            break
        else:
            print(f"ℹ️ Current status: {status}. Rechecking in {check_interval} seconds...")

        time.sleep(check_interval)

if __name__ == "__main__":
    endpoint_name = input("Enter your SageMaker endpoint name: ").strip()
    if endpoint_name:
        wait_for_endpoint(endpoint_name)
    else:
        print("⚠️ Endpoint name cannot be empty.")
