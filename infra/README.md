# Infrastructure

First time:

1. Create the GCP project and set a budget with alerts at $25, $50 and $100 in the console.
2. Create the state bucket, then enable the `backend "gcs"` block in `versions.tf`:
   `gcloud storage buckets create gs://YOUR_PROJECT_ID-tfstate --location=us-central1`
3. `terraform init && terraform plan -var project_id=YOUR_PROJECT_ID`

Still to add: Workload Identity Federation for GitHub Actions, Cloud Run service, alert policies, budget alert.
