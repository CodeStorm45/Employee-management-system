email_clicks = ["USR001","USR002","USR003","USR001","USR004","USR005"]
sms_clicks =  ["USR003","USR004","USR006","USR004","USR007","USR001"]
push_clicks = ["USR001","USR005","USR008","USR009","USR001","USR010"]

register_users = ["USR001", "USR002", "USR003", "USR004", "USR005", "USR006", "USR007", "USR008"]



print("-----------------*Clean uniques campain datas*-------------------")
email = set(email_clicks)
sms = set(sms_clicks)
push = set(push_clicks)

print(f"email_ids : {email}")
print(f"sms_ids : {sms}")
print(f"push_ids : {push}")

print("-----------------*Clean vip campain datas*-------------------")
vip_users = email.intersection(sms,push)
if not vip_users:
    print("no vip_users")
else:
    print(f"the total vip customers: {len(vip_users)} : {vip_users}")


print("-----------------*Clean unique reach campain datas*-------------------")
total_reach_ids = email.union(sms,push)
print(F"the total unique reach are {len(total_reach_ids)} : {total_reach_ids}")

print("-----------------*email reach campain datas*-------------------")
email_only = email.difference(sms,push)
print(f"the email only users are {len(email_only)} : {email_only}")
fraud_ids = total_reach_ids.difference(register_users)

print("-----------------*fraud users campain datas*-------------------")
if total_reach_ids.issubset(register_users):
    print("Security check passed successfully")

else:
    print(f"Security check not passed and fraud ids were detected: {fraud_ids}")





