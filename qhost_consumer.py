import boto3
import socket
from pprint import pprint
from time import sleep

session = boto3.Session(profile_name='dev')

sqs = session.resource('sqs')
hostname = socket.gethostname()
print(hostname)

queue = sqs.create_queue(QueueName = "qhost-{}".format(hostname),
                         Attributes = {'DelaySeconds': '5'})

print (queue.url)
while True:
    sleep(5)
    for message in queue.receive_messages():
        print(message.body)
        message.delete()
