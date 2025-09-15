import json           # for json.load(... endpoints.json file ...)
import time           # for sleep(...)
import argparse       # for C.L.I. flags
import logging        # for logging :)
import sys
import requests

ENDPOINTS_CONFIG_FILENAME="endpoints.json"

http_method_mapping = {
    "GET": requests.get,
    "POST": requests.post,
    "DELETE": requests.delete
}

logger = logging.getLogger(__name__)
def send_requests(endpoints: list) -> None:
    logging.basicConfig(
        stream=sys.stdout,
        level=logging.INFO,
        format='[%(asctime)s] {%(filename)s:%(lineno)d} %(levelname)s - %(message)s'
    )
    for endpoint in endpoints:
        url = endpoint["url"]
        method = endpoint["method"]
        body = endpoint["body"]
        code = endpoint["code"]
        resp = http_method_mapping[method](url)
            
        logger.info(f'{url} {resp.text} ({body})')
        if resp.text != body:
            # here we didn't get the right response
            # so we should create a focalboard.onlinedi.vision ticket
            pass

def main_loop(endpoints: list, seconds_to_sleep: int) -> None:
    while True:
        send_requests(endpoints)
        time.sleep(seconds_to_sleep)

if __name__ == '__main__':

    cli_args_parser = argparse.ArgumentParser(description = "This is the Team Notifier of the Online Division team.")
    cli_args_parser.add_argument("-s", "--seconds", help = "Seconds to wait between API callbacks.", default=1)
    args = cli_args_parser.parse_args()

    with open(ENDPOINTS_CONFIG_FILENAME, "r") as ep_file:
        main_loop(
            json.load(ep_file)['endpoints'],
            int(args.seconds)
        )
