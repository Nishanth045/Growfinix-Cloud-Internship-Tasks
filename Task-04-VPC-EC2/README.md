# Growfinix Task 4 | Virtual machines and basic networking

Nishanth K • Cloud Computing • 16 December 2026

## What was deployed

A CloudFormation stack in Sydney (ap-southeast-2) launched one Amazon Linux 2023 t3.micro in a public subnet. The subnet route table sends traffic for 0.0.0.0/0 to the attached internet gateway. The instance received a public IPv4 address. No NAT gateway or Elastic IP was requested.

| Inbound TCP | Source | Purpose |
| --- | --- | --- |
| 80 | 0.0.0.0/0 | HTTP |
| 443 | 0.0.0.0/0 | HTTPS |
| 22 | One student public IPv4 address with /32 | SSH network access |

The security group had no other ingress rules. No persistent SSH key was created. SSH authentication and trusted TLS were outside the network rule test. The student IP is a masked deployment parameter and is omitted from the evidence.

## How to review

Compare the rule list in Growfinix4.json with the live checks in evidence.txt. The checks matched the instance VPC, subnet and only attached security group to CloudFormation resources. They verified the subnet association, active route to the internet gateway, exact IPv4 sources and TCP ports, and absence of IPv6, prefix list or security group sources.

## Reproduction

Use an authorized training project in Sydney. Confirm the regional Amazon Linux AMI and free-plan eligibility before running. Create a stack from Growfinix4.json and supply your own current public IPv4 address followed by /32 for StudentCidr. Do not enter an open SSH range. Allow creation to finish, then check EC2 status, the attached security group and the subnet route table. This template may consume credits for compute, disk and public IPv4. User data requests a shutdown after 20 minutes with termination on shutdown. Delete the stack after collecting evidence and check for remaining resources. Shutdown alone does not remove the VPC.

## Demo narration

I launched Amazon Linux in a custom VPC and connected the public subnet to an internet gateway. My security group allows public web traffic on ports 80 and 443. Only my own IPv4 address can reach port 22. I checked the actual rules and the route against the running instance. Both AWS health checks passed.
## Live HTTP test

The first connections were refused while cloud-init installed packages. After initialization, a request from AWS CloudShell to the public IPv4 address returned HTTP 200. The response body contained the expected Growfinix Task 4 heading. The test used HTTP. The firewall also allowed TCP 443, but no trusted HTTPS certificate was tested.
For a future live deployment, use Python 3 with boto3 and authenticated AWS read access. Set MYCIDR to the same student IPv4 /32 and STK to the stack name. Run python3 verify.py after initialization. This reusable version of the checks requires a running stack.

## Cleanup result

AWS reported DELETE_COMPLETE for all nine stack resources. A separate check confirmed that the instance terminated and no matching volume or VPC remained. The endpoint is no longer live.

## Walkthrough illustration

![Animated walkthrough still](walkthrough.png)
