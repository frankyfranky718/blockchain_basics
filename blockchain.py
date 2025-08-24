# genesis block is the first one, special since it has no prior block

from block import Block

class ErnestoBlockChain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, '04/3/1977', 'BlockchainTrainingAlliance.com', '0')

    def get_last_block(self):
        return self.chain[-1] # current self.chain is a list

    def add_block(self, new_block):
        new_block.prior_hash = self.get_last_block().hash
        new_block.hash = new_block.create_hash()
        self.chain.append(new_block)

    def is_bc_valid(self):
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
    ernesto_chain = ErnestoBlockChain()

    ernesto_chain.add_block(Block(1, '04/3/1977', 'amount = 7'))
    ernesto_chain.add_block(Block(2, '04/3/1977', 'amount = 8'))
    ernesto_chain.add_block(Block(3, '04/3/1977', 'amount = 9'))

    import json
    print(json.dumps(ernesto_chain.chain, default=lambda o: o.__dict__, indent=4))

if __name__ == '__main__':
    main()
