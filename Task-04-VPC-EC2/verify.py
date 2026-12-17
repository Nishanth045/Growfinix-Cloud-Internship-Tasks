"""Read-only AWS checks for a live copy of the lab. Requires boto3."""
import boto3, os, datetime, urllib.request, ipaddress
cf = boto3.client("cloudformation",region_name="ap-southeast-2")
ec = boto3.client("ec2",region_name="ap-southeast-2")
name = os.getenv("STK","Growfinix-Network-Lab")
cidr = ipaddress.IPv4Network(os.environ["MYCIDR"])
if cidr.prefixlen != 32 or not cidr.network_address.is_global:
    raise ValueError("Use your public IPv4 address with /32")
def require(condition, message):
    if not condition:
        raise RuntimeError(message)
s = cf.describe_stacks(StackName=name)["Stacks"][0]
require(s["StackStatus"]=="CREATE_COMPLETE","Check stack state")
r = {a["LogicalResourceId"]:a["PhysicalResourceId"] for a in cf.list_stack_resources(StackName=name)["StackResourceSummaries"]}
i = ec.describe_instances(InstanceIds=[r["Linux"]])["Reservations"][0]["Instances"][0]
require(i["State"]["Name"]=="running" and i["VpcId"]==r["Network"] and i["SubnetId"]==r["PublicSubnet"] and i.get("PublicIpAddress"),"Check instance networking")
require([g["GroupId"] for g in i["SecurityGroups"]]==[r["WebAccess"]],"Unexpected group")
t = ec.describe_route_tables(RouteTableIds=[r["Routes"]])["RouteTables"][0]
require(any(x.get("SubnetId")==i["SubnetId"] for x in t["Associations"]),"Subnet association")
require(any(x.get("DestinationCidrBlock")=="0.0.0.0/0" and x.get("GatewayId")==r["Gateway"] and x["State"]=="active" for x in t["Routes"]),"Gateway route")
g = ec.describe_security_groups(GroupIds=[r["WebAccess"]])["SecurityGroups"][0]["IpPermissions"]
require(len(g)==3 and all(x["IpProtocol"]=="tcp" and x["FromPort"]==x["ToPort"] and len(x["IpRanges"])==1 and not (x["Ipv6Ranges"] or x["UserIdGroupPairs"] or x["PrefixListIds"]) for x in g),"Unexpected ingress")
ports = {x["FromPort"]:x["IpRanges"][0]["CidrIp"] for x in g}
require(ports=={80:"0.0.0.0/0",443:"0.0.0.0/0",22:str(cidr)},"Source or port mismatch")
print(datetime.datetime.now(datetime.timezone.utc), "EC2, route and ingress checks passed")
with urllib.request.urlopen("http://"+i["PublicIpAddress"]+"/",timeout=8) as response:
    require(response.status==200 and b"Growfinix | Task 4" in response.read(),"Unexpected web response")
    print("HTTP 200 | Growfinix Task 4 page verified")
