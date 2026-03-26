from web3 import Web3
import json
from flask import Flask, request, jsonify
from flask import render_template
import hashlib

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("index.html")


# Connect to Ganache
w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:7545"))

# Load ABI
with open("abi.json") as f:
    abi = json.load(f)

# Contract address
contract_address = "0xd9145CCE52D386f254917e481eB44e9943F39138"

contract = w3.eth.contract(address=contract_address, abi=abi)

# Account + private key (from Ganache)
account = w3.eth.accounts[0]
private_key = "0xd4adcde883b7b180b8833796cbfb5c0acd9dddbdd3fafa7c92251be212435427"


# 🔐 Hash function
def generate_hash(file):
    sha256 = hashlib.sha256()
    sha256.update(file.read())
    return sha256.hexdigest()


# 📤 Upload → Mint NFT
@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']
    file_hash = generate_hash(file)

    # 🔥 Get current token count BEFORE transaction
    current_count = contract.functions.tokenCount().call()

    txn = contract.functions.uploadFile(file_hash).build_transaction({
        'from': account,
        'nonce': w3.eth.get_transaction_count(account),
        'gas': 2000000,
        'gasPrice': w3.to_wei('20', 'gwei')
    })

    signed_txn = w3.eth.account.sign_transaction(txn, private_key)
    tx = w3.eth.send_raw_transaction(signed_txn.rawTransaction)

    # 🔥 New token ID will be:
    new_token_id = current_count + 1

    return jsonify({
        "hash": file_hash,
        "tx": tx.hex(),
        "token_id": new_token_id
    })

# 🔍 Verify
@app.route('/verify', methods=['POST'])
def verify():
    file = request.files['file']
    token_id = int(request.form['token_id'])

    current_hash = generate_hash(file)

    blockchain_data = contract.functions.getFile(token_id).call()
    blockchain_hash = blockchain_data[0]

    if current_hash == blockchain_hash:
        return jsonify({"status": "VALID"})
    else:
        return jsonify({"status": "TAMPERED"})

@app.route('/details/<int:token_id>')
def details(token_id):
    data = contract.functions.getFile(token_id).call()
    
    return jsonify({
        "token_id": token_id,
        "hash": data[0],
        "timestamp": data[1]
    })

if __name__ == '__main__':
    app.run(debug=True)