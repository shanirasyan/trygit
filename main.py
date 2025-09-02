FILEPATH = r'C:\Users\Mamriot_User\Desktop\shani\mamriot_yb\3_ransomware_gates\192.168.10.4\var\logs\network\tcpdump00013419.log'
read_file = open(FILEPATH, 'r')

ip_list = []
for line in read_file:
    line_list = line.split(' ')
    ip_port = line_list[2]
    ip = ip_port.split(':')[0]
    if ip not in ip_list:
        first_ip_member = ip.split('.')[0]
        if first_ip_member.isnumeric() == True:
            ip_list.append(ip)

for ip in ip_list:
    if ip != '192.168.10.4' and ip != '8.8.8.8':
        print(ip)
    else:
        continue

# 192.168.86.22
# 192.168.30.10
# 192.168.151.1
