# genesis block is the first one, special since it has no prior block

from block import Block
from transaction import Transaction
import time

class BlockChain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
        self.difficulty = 2
        self.pending_transactions = []
        self.mining_reward = 10  # reward for mining a block

    def create_genesis_block(self):
        return Block(time.time(), [], '0')

    def get_last_block(self):
        return self.chain[-1] # current self.chain is a list

    def mine_pending_transactions(self, mining_reward_address):
        # create a new block with the pending transactions
        # mine the block to get the nonce and hash
        # add the block to the chain
        # reward the miner with the mining reward

        block = Block(time.time(), self.pending_transactions, self.get_last_block().hash)
        block.mine_block(self.difficulty)  # get the nonce and hash for the block
        self.add_block(block)

        # the original transactions are done,
        # clear the pending transactions
        # reward the miner
        self.pending_transactions = [Transaction(None, mining_reward_address, self.mining_reward)]

    def create_transaction(self, transaction):
        self.pending_transactions.append(transaction)

    def get_balance_of_address(self, address):
        balance = 0
        # go thru each block in the chain
        for block in self.chain:
            # go thru each transaction in the block
            for transaction in block.transactions:
                if transaction.from_addr == address:
                    balance -= transaction.amount
                if transaction.to_addr == address:
                    balance += transaction.amount
        return balance

    def add_block(self, new_block):
        new_block.prior_hash = self.get_last_block().hash
        new_block.hash = new_block.create_hash()
        self.chain.append(new_block)

    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            prior_block = self.chain[i-1]

            # check current hash
            if current_block.hash != current_block.create_hash():
                return False

            if current_block.prior_hash != prior_block.hash:
                return False

        return True

def main():
    ernesto_chain = BlockChain()

    # create transactions on the chain
    ernesto_chain.create_transaction(Transaction('address1', 'address2', 75))
    ernesto_chain.create_transaction(Transaction('address2', 'address1', 75))

    # Mine the pending transactions, miner is independent of the transactions
    print("Starting the mining process...")
    ernesto_chain.mine_pending_transactions('miner_address')

    # Check the balance of the miner
    print(f"Balance of the miner's wallet: {ernesto_chain.get_balance_of_address('miner_address')}")

    # Mine again to receive the award
    print("Mining again to receive the reward...")
    ernesto_chain.mine_pending_transactions('miner_address')

    # Check the balance of the miner again
    print(f"Balance of the miner's wallet: {ernesto_chain.get_balance_of_address('miner_address')}")

    import json
    print(json.dumps(ernesto_chain.chain, default=lambda o: o.__dict__, indent=4))

if __name__ == '__main__':
    main()
