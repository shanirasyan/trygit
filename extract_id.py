"""Get name of people who logged in hospital_info_center.exe
on 2024-01-10 11:01:45 to 2024-01-10 12:08:15
from login_data.csv
getting IDs of the ones suitable
from clients_data.csv
manually checking each id in hospital_info_center.exe
"""

LOGIN_DATA_PATH = r'C:\Users\Mamriot_User\Desktop\shani\mamriot_yb\3_ransomware_gates\192.168.10.4\decrypted!\login_data.csv'
CLIENTS_DATA_PATH = r'C:\Users\Mamriot_User\Desktop\shani\mamriot_yb\3_ransomware_gates\192.168.30.10\decrypted!!\clients_data.csv'

open_login_data = open(LOGIN_DATA_PATH, 'r')

possible_list = []
for line1 in open_login_data:
    if "2024-01-10" in line1:
        line_list1 = line1.split(',')
        possible_list.append(line_list1[1])
print(possible_list)


open_clients_data = open(CLIENTS_DATA_PATH, 'r')

id_list = []
for line2 in open_clients_data:
    for name in possible_list:
        if name in line2:
            line_list2 = line2.split(',')
            id_list.append(line_list2[0])
print(id_list)