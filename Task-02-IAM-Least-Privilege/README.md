# Group permissions for a mock company

| Group | Allowed work | Expected restriction |
| --- | --- | --- |
| Growfinix-Developers | Inspect EC2 inventory and request t3.micro instances in Sydney | No invoice access or larger instance types |
| Growfinix-Billing | List invoice summaries and read invoice PDFs | No EC2 launches |
| Growfinix-Auditors | Inspect instances, security groups and IAM group names | No invoices or EC2 launches |

## Test record

On 16 December the original custom policies passed 12 AWS simulation checks across Developers (3), Billing (4) and Auditors (5). An AWS Organizations service control policy blocked CreateGroup. The lab did not create users or deploy groups.

The included CloudFormation template adapts the earlier design to Sydney. It is a reference version, reviewed locally, distinct from the policies used for the original simulation. Test each PolicyDocument in the IAM policy simulator before deploying in an authorized sandbox. Compare RunInstances for t3.micro and t3.large, GetInvoicePDF, ListInvoiceSummaries and DescribeInstances. Include the instance type context and dependent EC2 resources for launch tests. Other attached policies and organization controls can affect real access.

## Walkthrough illustration

![Animated walkthrough still](walkthrough.png)
