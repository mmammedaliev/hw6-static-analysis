# These methods belong to the client API or are called by the test suite.
# Vulture is run against src only in the main chain.
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client

Client.get_account_manager
IAuthorizationSource.ping
ApiClient.ping
