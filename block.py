import hashlib
class Block:
    def __init__(self, index, timestamp, data, prior_hash=''):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.prior_hash = prior_hash
        self.hash = self.create_hash()

    def create_hash(self):
        block_string = f"{self.index}{self.prior_hash}{self.timestamp}{self.data}".encode()
        return hashlib.sha256(block_string).hexdigest()

def main():
    b = Block(3, '2024-01-01 12:00:00', 'Sample Data', '0000000000000000')
    print(b.hash)

if __name__ == '__main__':
    main()

