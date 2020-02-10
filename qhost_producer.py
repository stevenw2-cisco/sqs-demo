import boto3
import random
from pprint import pprint
from time import sleep

session = boto3.Session(profile_name='dev')

sqs = session.resource('sqs')

API_MESSAGES = [
    "UPDATE IPTABLES",
    "DEPLOY_POOL",
    "POOL DOWN"
]

while True:
    queues = [x for x in sqs.queues.all()]
    if queues:
        q = random.choices(queues)[0]
        queue_name = q.url.rsplit('/', 1)[1]
        if queue_name.startswith('qhost-'):
            message_to_send = random.choice(API_MESSAGES)
            print("Sending {} API command {} ".format(queue_name, message_to_send))
            q.send_message(MessageBody=message_to_send)
        
    sleep(15)