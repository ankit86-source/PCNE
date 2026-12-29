from netmiko import ConnectHandler

routers=['10.255.1.101','10.255.1.102','10.255.1.103']

for ip_add in routers:
    print(f'SSH connection is being initiated with {ip_add}')
    ssh_conn=ConnectHandler(host=ip_add,username='admin',password='cisco',device_type='cisco_ios')
    print(f'SSH connection is established with {ip_add}')
    loopback_cmds=['interface loopback1','ip address 192.168.0.1 255.255.255.252','desc Configured with AS Netmiko','no shut']
    int_conf=ssh_conn.send_config_set(loopback_cmds)
    print(int_conf)
    int_brief=ssh_conn.send_command('show ip int bri')
    print(int_brief)