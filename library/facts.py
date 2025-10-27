#!/usr/bin/python
from ansible.module_utils.basic import AnsibleModule
import platform
import socket

def main():
    module = AnsibleModule(argument_spec={})
    
    # Собираем факты о системе
    result = {
        'changed': False,
        'ansible_facts': {
            'custom_system_facts': {
                'hostname': socket.gethostname(),
                'platform': platform.system(),
                'platform_version': platform.version(),
                'architecture': platform.architecture()[0],
                'python_version': platform.python_version()
            }
        }
    }
    
    module.exit_json(**result)

if __name__ == '__main__':
    main()