import json
import boto3

ses = boto3.client('ses', region_name='ap-south-1')

SENDER = "shreenidhihr29@gmail.com"
RECEIVER = "shreenidhihr29@gmail.com"

def lambda_handler(event, context):
    try:
        # Check if event came from SNS
        if 'Records' in event:
            sns_message = event['Records'][0]['Sns']['Message']
        else:
            # Manual test or direct invocation
            sns_message = json.dumps(event)

        subject = "⚠️ AWS Budget Alert"
        body = f"""
AWS Budget Alert Triggered!

Message:
{sns_message}
"""

        ses.send_email(
            Source=SENDER,
            Destination={'ToAddresses': [RECEIVER]},
            Message={
                'Subject': {'Data': subject},
                'Body': {'Text': {'Data': body}}
            }
        )

        return {
            'statusCode': 200,
            'body': 'Email sent successfully'
        }

    except Exception as e:
        print("ERROR:", str(e))
        raise e
