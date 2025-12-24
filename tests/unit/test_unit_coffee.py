from eth_utils import to_wei
import boa
from tests.conftest import SEND_VALUE

RANDOM_USER = boa.env.generate_address("non_owner")

def test_price_feed_is_correct(coffee, eth_usd):
    assert coffee.PRICE_FEED() == eth_usd.address

def test_starting_values(coffee, account):
    assert coffee.MINIMUM_USD() == to_wei(5, "ether")
    assert coffee.OWNER() == account.address

def test_fund_fails_without_enough_eth(coffee):
    with boa.reverts():
        coffee.fund()

def test_fund_with_money(coffee, account):
    boa.env.set_balance(account.address, SEND_VALUE)
    coffee.fund(value=SEND_VALUE)
    funder = coffee.funders(0)
    assert funder == account.address
    assert coffee.funder_to_amount_funded(funder) == SEND_VALUE

def test_non_owner_cannot_withdraw(coffee_funded, account):
    with boa.env.prank(RANDOM_USER):
        with boa.reverts("Not the contract owner!"):
            coffee_funded.withdraw()

def test_owner_can_withdraw(coffee_funded):
    with boa.env.prank(coffee_funded.OWNER()):
        coffee_funded.withdraw()
    assert boa.env.get_balance(coffee_funded.address) == 0

def test_fund_with_10_funders(coffee):
    total = 0
    users = []
    starting_owner_balance = boa.env.get_balance(coffee.OWNER())

    for _ in range(10):
        user = boa.env.generate_address()
        amount = 10**17
        boa.env.set_balance(user, amount)
        users.append(user)
        total += amount

    for user in users:
        with boa.env.prank(user):
            coffee.fund(value=10**17)
    
    with boa.env.prank(coffee.OWNER()):
        coffee.withdraw()

    assert boa.env.get_balance(coffee.OWNER()) == total + starting_owner_balance
    assert boa.env.get_balance(coffee.address) == 0

def test_get_rate(coffee):
    assert coffee.get_eth_to_usd_rate(SEND_VALUE) > 0
