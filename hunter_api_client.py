"""Hunter.io API client module."""

import json
import logging
from typing import Any

import requests

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class HunterAPIClient:
    """Client for interacting with Hunter.io API."""

    base_url = 'https://api.hunter.io/v2/'
    http_ok = 200

    def email_verifier(self, mail: str, api_key: str) -> Any:
        """Verify an email using Hunter.io API."""
        verifier_url = '{0}email-verifier?email={1}&api_key={2}'.format(self.base_url, mail, api_key)
        resp = requests.get(url=verifier_url, timeout=10)
        if resp.status_code == self.http_ok:
            return resp.json()['data']['status']
        data_str = resp.content.decode('utf-8')
        return json.loads(data_str)['errors'][0]['details']

    def get_account_infos(self, api_key: str) -> Any:
        """Get account info using Hunter.io API."""
        account_url = '{0}account?api_key={1}'.format(self.base_url, api_key)
        resp = requests.get(url=account_url, timeout=10)
        if resp.status_code == self.http_ok:
            return resp.json()['data']
        data_str = resp.content.decode('utf-8')
        return json.loads(data_str)['errors'][0]['details']


if __name__ == '__main__':
    client = HunterAPIClient()
    api_key = 'yourApiKey'
    mail = 'example@example.com'
    logger.info(client.email_verifier(mail, api_key))
    logger.info(client.get_account_infos(api_key))
