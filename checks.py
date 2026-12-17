import json
from pathlib import Path

root = Path(__file__).resolve().parent
def read(pattern):
    return json.loads(next(root.glob(pattern)).read_text(encoding='utf-8'))

site = next(root.glob('Task-01*/hosting.yaml')).read_text()
assert 'redirect-to-https' in site and 'BlockPublicPolicy: true' in site
print('01  HTTPS redirect and S3 public policy block')
groups = read('Task-02*/groups.json')['Resources']
assert set(groups) == {'Developers', 'Billing', 'Auditors'}
for name, group in groups.items():
    statements = group['Properties']['Policies'][0]['PolicyDocument']['Statement']
    actions = {action for st in statements if st['Effect'] == 'Allow'
               for action in ([st['Action']] if isinstance(st['Action'], str) else st['Action'])}
    assert ('invoicing:GetInvoicePDF' in actions) == (name == 'Billing')
    assert ('ec2:RunInstances' in actions) == (name == 'Developers')
print('02  Three groups with separate invoice and launch permissions')
rule, = read('Task-03*/lifecycle.json')['Rules']
assert rule['Filter']['Prefix'] == 'videos/' and rule['Status'] == 'Enabled'
assert rule['Transitions'] == [{'Days': 30, 'StorageClass': 'GLACIER'}]
print('03  Day 30 Glacier transition for videos/')
net = read('Task-04*/Growfinix4.json')['Resources']
rules = net['WebAccess']['Properties']['SecurityGroupIngress']
assert len(rules) == 3 and all(r['IpProtocol']=='tcp' and r['FromPort']==r['ToPort'] for r in rules)
assert {r['FromPort']: r['CidrIp'] for r in rules} == {80:'0.0.0.0/0',443:'0.0.0.0/0',22:{'Ref':'StudentCidr'}}
print('04  Web ports public and SSH parameterized')
budget = read('Task-05*/budget.json')['Resources']['Monthly']['Properties']
assert budget['Budget']['BudgetLimit'] == {'Amount':10,'Unit':'USD'}
alerts = budget['NotificationsWithSubscribers']
assert {(a['Notification']['NotificationType'],a['Notification']['Threshold']) for a in alerts} == {('ACTUAL',85),('ACTUAL',100),('FORECASTED',100)}
assert len(alerts)==3 and all(a['Subscribers'][0]['SubscriptionType']=='EMAIL' for a in alerts)
print('05  Monthly USD 10 budget with three email alerts')
