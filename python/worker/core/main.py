from conductor.client.automator.task_handler import TaskHandler
from conductor.client.configuration.configuration import Configuration
{{#auth_key}}
from conductor.client.configuration.settings.authentication_settings import AuthenticationSettings
{{/auth_key}}
from worker import *

def main():
{{#auth_key}}
    configuration = Configuration(server_api_url='{{server_url}}',
        authentication_settings=AuthenticationSettings(key_id='{{auth_key}}',
                                    key_secret='{{auth_secret}}'))
{{/auth_key}}
{{^auth_key}}
    configuration = Configuration(server_api_url='{{server_url}}')
{{/auth_key}}
    task_handler = TaskHandler(
        configuration=configuration,
        scan_for_annotated_workers=True
    )
    task_handler.start_processes()

if __name__ == '__main__':
    main()
