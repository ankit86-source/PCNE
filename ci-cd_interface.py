from netmiko import ConnectHandler

routers=['10.255.1.101','10.255.1.102','10.255.1.103']

for ip_add in routers:
    print(f'SSH connection is being initiated with {ip_add}')
    routers_details={'host':ip_add,'username':'admin','password':'cisco','device_type':'cisco_ios'}
    ssh_conn=ConnectHandler(**routers_details)
    print(f'SSH connection is established with {ip_add}')
    loopback_cmds=['interface loopback3','ip address 192.168.3.1 255.255.255.252','desc Configured with AS CI CD Pipeline','no shut']
    int_conf=ssh_conn.send_config_set(loopback_cmds)
    print(int_conf)
    int_brief=ssh_conn.send_command('show ip int bri')
    print(int_brief)
    myfile=open(r'/home/expert/Desktop/CI-CD.py/output.txt','a')
    myfile.write("The below output is fetched from device " + ip_add)
    myfile.write("\n\n" + int_brief + "\n\n")
    myfile.close()