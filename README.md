# Growfinix Cloud Internship Tasks

Nishanth K · Cloud Computing · December 2026

I used AWS to host a property tour, model team permissions, archive video files, run a temporary web server and monitor spending.

| Lab | Implementation and evidence | Remaining work |
| --- | --- | --- |
| [01 · Static hosting](Task-01-Static-Website-Hosting/) | [Manresa tour](https://d3r5wcqxruuqnw.cloudfront.net/) on CloudFront with a private S3 origin and HTTPS | Custom domain and matching certificate |
| [02 · IAM](Task-02-IAM-Least-Privilege/) | Original policies passed 12 simulation checks | Organization policy blocked group creation |
| [03 · Media archive](Task-03-Media-Archiving/) | S3 upload succeeded and the 30-day rule was enabled | Observe the scheduled transition later |
| [04 · VPC and EC2](Task-04-VPC-EC2/) | [HTTP 200, health checks and cleanup](Task-04-VPC-EC2/evidence.txt) | Temporary stack removed |
| [05 · Cost monitoring](Task-05-Billing-Alerts/) | USD 10 monthly budget with three alerts to one verified address | CloudWatch billing region unavailable |

## Reproduce the checks

Run `python checks.py` from the repository root for offline configuration checks. The script makes no AWS requests. For the live site, run `bash Task-01-Static-Website-Hosting/verify.sh` on a machine with curl. The individual folders describe the AWS checks and limitations. Review resource charges before deploying any sandbox templates.
