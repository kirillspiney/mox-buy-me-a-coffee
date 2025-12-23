from moccasin.config import get_active_network
from moccasin.boa_tools import VyperContract
from script.deploy_mocks import deploy_feed
from src import buy_me_a_coffee

def deploy_coffee(price_feed: str):
    buy_me_a_coffee.deploy(price_feed)

def moccasin_main():
    active_network = get_active_network
    price_feed: VyperContract = deploy_feed()
    coffee = buy_me_a_coffee.deploy(price_feed)
    print("Coffee deployed at ", coffee.address)