# Monthly spending notifications

On 17 December 2026 the Growfinix Monthly Cost budget showed USD 0.00 against USD 10.00. One verified email address was subscribed to all three alerts.

| Basis | Trigger | Purpose |
| --- | --- | --- |
| Actual | Above 85% ($8.50) | Investigate early |
| Forecast | Above 100% ($10) | Review projected overrun |
| Actual | Above 100% ($10) | Investigate the overrun |

Review the Alerts tab in AWS Budgets and compare it with budget.json. This CloudFormation example takes a private AlertEmail parameter. Use it only in a separate sandbox without a budget of the same name. Confirm the subscriber and check each threshold. No overrun was induced and email delivery was not tested. Notifications depend on billing updates and do not stop resources.

The project was limited to Sydney. The console denied access to Northern Virginia for the separate CloudWatch billing alarm. No plan upgrade was made and no CloudWatch alarm was deployed.

## Walkthrough illustration

![Animated walkthrough still](walkthrough.png)
