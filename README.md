# Hyperliquid SDK Scripts

A collection of utility scripts for interacting with Hyperliquid's EVM contracts and blockchain operations.

## Setup

### 1. Configuration

First, copy the example configuration file and add your credentials:

```bash
cp config.json.example config.json
```

Edit `config.json` and add either your private key OR keystore path:

```json
{
    "keystore_path": "",
    "secret_key": "YOUR_PRIVATE_KEY_HERE",
    "account_address": ""
}
```

**Option 1: Using Private Key**
- Set `secret_key` to your private key (with or without '0x' prefix)
- Leave `keystore_path` empty

**Option 2: Using Keystore File**
- Set `keystore_path` to the path of your keystore JSON file
- Leave `secret_key` empty
- You'll be prompted for your keystore password when running scripts

**Note:** The `account_address` field is optional. If left empty, it will default to the address derived from your private key/keystore.

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

## Scripts

### finalize-evm-contract.py

Finalizes an EVM contract on Hyperliquid. This script allows you to finalize a contract using different input methods.

#### Usage

```bash
python finalize-evm-contract.py --token <TOKEN_ID> --input <INPUT_TYPE> --network <NETWORK>
```

#### Arguments

- `--token` (required): The token index/ID
  - Example: For `coreSpot` with `"index": 1472`, use `--token 1472`

- `--input` (required): The input type for contract finalization
  - **Number**: Use the nonce from `requestEvmContract` response
    - Example: If `requestEvmContract` returned `{'nonce': 42}`, use `--input 42`
    - This will be converted to `{"create": {"nonce": 42}}`
  - **`first`**: Uses `firstStorageSlot`
  - **`custom`**: Uses `customStorageSlot`

- `--network` (required): The network to use
  - `testnet`: Uses Hyperliquid testnet
  - `mainnet`: Uses Hyperliquid mainnet

#### Examples

```bash
# Finalize contract using nonce from requestEvmContract
python finalize-evm-contract.py --token 1472 --input 42 --network testnet

# Finalize contract using first storage slot
python finalize-evm-contract.py --token 1472 --input first --network mainnet

# Finalize contract using custom storage slot
python finalize-evm-contract.py --token 1472 --input custom --network testnet
```

#### Workflow

1. Call `requestEvmContract` (via API or another script) to get the nonce
   - Response will include: `{'nonce': <nonce_value>}`
2. Use that nonce value with this script:
   ```bash
   python finalize-evm-contract.py --token <TOKEN_ID> --input <nonce_value> --network <NETWORK>
   ```

### switch-block.py

Switches an account to enable or disable big blocks on the EVM.

#### Usage

```bash
python switch-block.py --network <NETWORK> --big-block <true|false>
```

#### Arguments

- `--network` (required): The network to use
  - `testnet`: Uses Hyperliquid testnet
  - `mainnet`: Uses Hyperliquid mainnet

- `--big-block` (required): Enable or disable big blocks
  - `true`: Enable big blocks
  - `false`: Disable big blocks

#### Examples

```bash
# Enable big blocks on testnet
python switch-block.py --network testnet --big-block true

# Disable big blocks on mainnet
python switch-block.py --network mainnet --big-block false
```

## Security Notes

- Never commit your `config.json` file to version control
- Keep your private keys and keystore files secure
- The example config file (`config.json.example`) is safe to commit as it contains no sensitive data

## Finding Token IDs

Token IDs can be found in the Hyperliquid API responses. For example:

```json
{
  "coreSpot": {
    "index": 1472,
    ...
  }
}
```

In this case, the token ID would be `1472`.
