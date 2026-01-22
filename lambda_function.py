import json

def lambda_handler(event, context):
    print("Received event: " + json.dumps(event))

    agent = event['agent']
    actionGroup = event['actionGroup']
    function = event['function']
    parameters = event.get('parameters', [])

    server_id = None
    reason = None

    for param in parameters:
        if param['name'] == 'server_id':
            server_id = param['value']
        if param['name'] == 'reason':
            reason = param['value']

    if server_id and reason:
        # In a real scenario, this would use boto3 to restart an EC2 instance
        response_text = f"Action Executed: RESTART command sent to Server {server_id}. Logged reason: {reason}. Status: REBOOTING."
    else:
        response_text = "Error: Missing Server ID or Reason for restart."

    response_body = {
        "TEXT": {
            "body": response_text
        }
    }

    action_response = {
        'actionGroup': actionGroup,
        'function': function,
        'functionResponse': {
            'responseBody': response_body
        }
    }

    return {'response': action_response, 'messageVersion': '1.0'}