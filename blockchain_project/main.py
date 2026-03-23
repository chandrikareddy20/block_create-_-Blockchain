from blockchain import Blockchain


# Create blockchain
my_blockchain = Blockchain()

# Add blocks
my_blockchain.add_block("First Block Data")
my_blockchain.add_block("Second Block Data")

# Print blocks
print("BLOCKCHAIN DATA:\n")

for block in my_blockchain.chain:
    print("Index:", block.index)
    print("Data:", block.data)
    print("Hash:", block.hash)
    print("Previous Hash:", block.previous_hash)
    print("-" * 40)

# Check validity
print("Is blockchain valid?", my_blockchain.is_chain_valid())

# 🔴 Tampering test
print("\nTampering with block data...\n")
my_blockchain.chain[1].data = "HACKED DATA"

# Check validity again
print("Is blockchain valid after tampering?", my_blockchain.is_chain_valid())