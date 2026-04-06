import boto3
from datetime import timezone

# Create a Bedrock client
client = boto3.client('bedrock')  # or 'bedrock' depending on your use case

# Fetch import jobs
response = client.list_import_jobs()

# Loop through jobs and compute duration
for job in response.get('importJobs', []):
    job_id = job['jobId']
    status = job['status']
    created_at = job['creationTime']
    updated_at = job.get('lastUpdatedTime') or job.get('completionTime')

    # Compute duration
    if created_at and updated_at:
        duration = updated_at - created_at
    else:
        duration = "N/A"

    print(f"Job ID: {job_id}")
    print(f"Status: {status}")
    print(f"Start Time: {created_at}")
    print(f"End Time: {updated_at}")
    print(f"Duration: {duration}")
    print("-" * 40)
