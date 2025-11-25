import argparse
import utils
import requests

from hyperliquid.utils import constants
from hyperliquid.utils.signing import get_timestamp_ms, sign_l1_action

# This example shows how to finalize an EVM contract
def main():
    parser = argparse.ArgumentParser(description="Finalize an EVM contract")
    parser.add_argument("--token", type=int, required=True, help="Token index")
    parser.add_argument("--input", required=True, help="Input type: 'first', 'custom', or a number for nonce")
    parser.add_argument("--network", choices=["testnet", "mainnet"], required=True, help="Network to use")

    args = parser.parse_args()

    # Determine API URL based on network
    api_url = constants.TESTNET_API_URL if args.network == "testnet" else constants.MAINNET_API_URL
    print(api_url)

    # Determine input value
    if args.input.lower() == "first":
        input_value = "firstStorageSlot"
    elif args.input.lower() == "custom":
        input_value = "customStorageSlot"
    else:
        try:
            nonce_value = int(args.input)
            input_value = {"create": {"nonce": nonce_value}}
        except ValueError:
            print(f"Error: --input must be 'first', 'custom', or a number")
            return

    address, info, exchange = utils.setup(api_url, skip_ws=True)

    finalize_action = {
            "type": "finalizeEvmContract",
            "token": args.token,
            "input": input_value,
        }
    nonce = get_timestamp_ms()
    signature = sign_l1_action(exchange.wallet, finalize_action, None, nonce, None, args.network == "mainnet")
    payload = {
        "action": finalize_action,
        "nonce": nonce,
        "signature": signature,
        "vaultAddress": None,
    }
    response = requests.post(api_url + "/exchange", json=payload, timeout=10)

    print(f"Status code: {response.status_code}")
    print(f"Response headers: {response.headers}")
    print(f"Response text: {response.text}")

    try:
        result = response.json()
        print(f"JSON response: {result}")
    except requests.exceptions.JSONDecodeError:
        print("Failed to decode JSON response")
        response.raise_for_status()

if __name__ == "__main__":
    main()