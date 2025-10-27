#!/usr/bin/python
from ansible.module_utils.basic import AnsibleModule
import datetime

def main():
    module = AnsibleModule(argument_spec={})
    
    # Собираем информацию
    result = {
        'changed': False,
        'message': 'Custom information module',
        'timestamp': str(datetime.datetime.now()),
        'module_data': {
            'name': 'custom_info',
            'version': '1.0',
            'author': 'Student'
        }
    }
    
    module.exit_json(**result)

if __name__ == '__main__':
    main()