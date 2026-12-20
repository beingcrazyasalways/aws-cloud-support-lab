# Architecture notes

## Goal
Serve a small web application with clear support boundaries: DNS → ALB → app tier → private database. Each layer can be checked independently during an incident.

## Design choices
- **Two AZs** for ALB and app subnets so one AZ issue does not remove the whole entry point.
- **Private app and DB subnets**: only the ALB is internet-facing.
- **Security groups by tier**: ALB allows 80/443 from the internet; app allows traffic only from the ALB security group; RDS allows 5432 only from the app security group.
- **RDS PostgreSQL** is private, encrypted and backed up. The endpoint is an output for the app configuration, never a public connection string in code.
- **S3** is for static assets/exports with Block Public Access enabled; access should be through the app or presigned URLs.
- **CloudWatch** alarm focuses on a signal support can act on: sustained high CPU on the ASG.

## Cost notes
- Default sizes are intentionally small for a lab.
- A NAT gateway is the main avoidable cost in many lab VPCs; for a short-lived lab, document whether private egress is truly needed before adding one.
- Always run `terraform destroy` after a lab session and check for leftover EBS snapshots, load balancers and NAT gateways.

## What I would add next
- HTTPS listener with ACM certificate and HTTP→HTTPS redirect
- WAF rules for common web attacks
- Centralised logs with retention and metric filters for 5xx rate
- Blue/green or rolling deployment notes for the ASG
