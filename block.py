import hashlib
import time
class Block:
    def __init__(self, timestamp, transactions, prior_hash=''):
        self.timestamp = timestamp
        self.transactions = transactions
        self.prior_hash = prior_hash
        self.nonce = 0
        self.hash = self.create_hash()

    def create_hash(self):
        block_string = (str(self.prior_hash) + str(self.timestamp) + str(self.transactions) + str(self.nonce)).encode()
        return hashlib.sha256(block_string).hexdigest()

    def mine_block(self, difficulty):
        # originally the block just contains the transactions info, and not ready to be on the chain
        # mine the block means computing the hash based on the chain's requirement (here is the difficulty)
        # once the hash is computed, the block is ready to be added to the chain
        target = '0' * difficulty
        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.create_hash()
        print(f"Block mined! Nonce: {self.nonce}, Hash: {self.hash}")



def main():
    b = Block(3, '2024-01-01 12:00:00', 'Sample Data', '0000000000000000')
    print(b.hash)

if __name__ == '__main__':
    main()

