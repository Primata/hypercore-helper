import argparse
import utils

from hyperliquid.utils import constants


# This example shows how to switch an account to use big blocks on the EVM
def main():
    parser = argparse.ArgumentParser(description="Switch an account to use big blocks on the EVM")
    parser.add_argument("--network", choices=["testnet", "mainnet"], required=True, help="Network to use")
    parser.add_argument("--big-block", type=lambda x: x.lower() == 'true', required=True, help="Enable (true) or disable (false) big blocks")

    args = parser.parse_args()

    # Determine API URL based on network
    api_url = constants.TESTNET_API_URL if args.network == "testnet" else constants.MAINNET_API_URL

    address, info, exchange = utils.setup(api_url, skip_ws=True)
    result = exchange.use_big_blocks(args.big_block)
    print(f"Big blocks {'enabled' if args.big_block else 'disabled'}: {result}")

if __name__ == "__main__":
    main()