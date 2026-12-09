# Deployment

Each deployment has a directory under `deploy/` with Helm values. The values set
`QUARRY_ENV` to pick the environment file. Secrets come from Kubernetes secrets.
