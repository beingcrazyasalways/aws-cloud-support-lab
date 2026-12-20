# Runbook: first-response cloud support checks

## 1. Confirm impact
- Who is affected: one user, one region, all users?
- Exact error text/status and first-seen time.
- Recent deploy, DNS, certificate or config change?

## 2. DNS does not resolve
- Resolve the hostname from a public resolver.
- Compare A/AAAA/CNAME with the expected ALB/CloudFront target.
- Check TTL before telling users to wait.
- Escalate with: hostname, resolver result, expected record, change time.

## 3. ALB returns 502/503
- Check target group health first.
- If targets are unhealthy, read app logs before changing security groups.
- Confirm the health-check path returns 200 quickly.
- Escalate with: target IDs, health reason, first error log line, deploy time.

## 4. App cannot connect to RDS
- Confirm RDS status is Available.
- Verify the DB security group allows 5432 only from the app security group.
- Check the app secret/env var name; do not paste secret values into tickets.
- Look for connection saturation and long-running queries.

## 5. High latency
- Split timing into DNS, TLS, time-to-first-byte and download.
- Check ASG CPU, ALB target response time and DB CPU/connections.
- Identify whether slowness is one endpoint or the whole app.

## Ticket evidence checklist
- Timestamp with timezone
- User impact and scope
- Exact error/status
- Checks performed and results
- Suspected layer: DNS, ALB, app, DB or dependency
- Next owner and requested action
