# AWS Cloud Support Lab

A cost-controlled AWS three-tier architecture lab by Suryansh Thakur. It is written as a support-ready blueprint: Terraform for the infrastructure, a small Python health-check helper, and runbooks for the incidents a cloud support engineer actually sees.

## What this lab shows
- VPC design with public/private subnets across two Availability Zones
- Application Load Balancer in front of an Auto Scaling group
- Private RDS PostgreSQL with security-group-only access from the app tier
- S3 bucket for static assets with public access blocked
- CloudWatch alarm for high CPU and a runbook for first-response triage
- Cost controls: small instance classes, single NAT gateway option documented, teardown checklist

## Honest status
This is a lab blueprint and support exercise. It has not been deployed to a paid AWS account. The Python helper is unit-tested locally; Terraform is written to be reviewed with `terraform fmt`, `terraform validate`, and `terraform plan` before any apply.

## Files
- `main.tf` — VPC, ALB, ASG, RDS, S3 and CloudWatch resources
- `variables.tf` — region, CIDRs, instance sizes and tags
- `outputs.tf` — ALB DNS name, VPC ID and RDS endpoint outputs
- `health_check.py` — HTTP/DNS/latency triage helper for support checks
- `test_health_check.py` — unit tests for the helper
- `ARCHITECTURE.md` — design notes and trade-offs
- `RUNBOOK.md` — first-response checks for 5xx, DB connection, DNS and latency incidents
- `diagram.mmd` — Mermaid architecture diagram

## Run the tests
```bash
python3 -m unittest test_health_check.py
```

## Support talking points
- Start with user impact, scope and time window before touching infrastructure.
- Separate DNS, load balancer, app and database faults with one check at each layer.
- Never open the database security group to the internet to “fix” connectivity.
- Record evidence: status codes, target health, CloudWatch graph window and recent deploys.
