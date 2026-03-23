from flask import Flask, render_template
from blockchain import Blockchain

app = Flask(__name__)
blockchain = Blockchain()

@app.route('/')
def index():
    # Create 5 blocks with sample transactions
    transactions = [
        "Ayesha sends 10 BTC to Ravi",
        "Ravi sends 5 BTC to John",
        "John sends 2 BTC to Meena",
        "Meena sends 1 BTC to Sara",
        "Sara sends 0.5 BTC to Alex"
    ]

    for tx in transactions:
        previous_block = blockchain.get_previous_block()
        proof = blockchain.proof_of_work(previous_block['proof'])
        previous_hash = blockchain.hash(previous_block)
        blockchain.create_block(proof, previous_hash, tx)

    return render_template('index.html', chain=blockchain.chain)

if __name__ == '__main__':
    app.run(debug=True)