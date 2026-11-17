
# source: https://docs.slack.dev/tools/python-slack-sdk/web
import logging
logging.basicConfig(level=logging.DEBUG)

import os
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from dotenv import load_dotenv

# Chargement des variables environnement
load_dotenv()

SLACK_BOT_TOKEN = os.environ["SLACK_BOT_TOKEN"]
CHANNEL = os.environ["CHANNEL"]

def send_message_slack(text_to_send:str,slack_token=SLACK_BOT_TOKEN,slack_channel=CHANNEL):
    client = WebClient(token=slack_token)
    try:
        response = client.chat_postMessage(
            channel=slack_channel,
            text=text_to_send
        )
        print("Message envoyé!")
    except SlackApiError as e:
        # You will get a SlackApiError if "ok" is False
        assert e.response["error"]    # str like 'invalid_auth', 'channel_not_found'