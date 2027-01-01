import random
import sys


SEED = 8
NONWORD = "@"

class Hashtable:
    """represent a hash table that stores prefixes and suffix lists.

    the table is created with a fixed size and uses linear probing to
    insert and find key/value pairs.
    """

    def __init__(self, size):
        """creates an empty hash table with specified integer size."""
        self._pairs = [None] * size
        self._size = size

    def _hash(self, key):
        """return the hash index for the string key using Horner's rule."""
        p = 0
        for c in key:
            p = 31 * p + ord(c)
        return p % self._size

    def put(self, key, value):
        """store a key and its value, replacing any existing value.
        key is a string and value is its associated suffix list.
        """
        index = self._hash(key)
        while self._pairs[index] is not None:
            if self._pairs[index][0] == key:
                self._pairs[index][1] = value
                return
            index = (index - 1) % self._size
        self._pairs[index] = [key, value]
    def get(self, key):
        """return the value for string key, or none if it is not there."""
        index = self._hash(key)
        start = index
        while self._pairs[index] is not None:
            if self._pairs[index][0] == key:
                return self._pairs[index][1]
            index = (index - 1) % self._size
            if index == start:
                return None
        return None

    def __contains__(self, key):
        """returns true when the string key is stored in the table."""
        return self.get(key) is not None
    def __str__(self):
        """return a string representation of the stored pairs."""
        return str(self._pairs)
    
def build_table(words, table, prefix_size):
    """adds every prefix and suffix from words to table.

    words is a list of source words, table is a Hashtable, and
    prefix_size is a positive integer. Return the filled table.
    """
    prefix = [NONWORD] * prefix_size
    for word in words:
        key = " ".join(prefix)
        if key in table:
            suffixes = table.get(key)
            suffixes.append(word)
        else:
            table.put(key, [word])
        prefix = prefix[1:] + [word]
    return table


def generate_text(table, prefix_size, word_count):
    """return up to word_count words chosen using the Markov table.
    """
    generated = []
    prefix = [NONWORD] * prefix_size
    while len(generated) < word_count:
        key = " ".join(prefix)
        suffixes = table.get(key)
        if suffixes is None:
            break
        if len(suffixes) == 1:
            word = suffixes[0]
        else:
            index = random.randint(0, len(suffixes) - 1)
            word = suffixes[index]
        generated.append(word)
        prefix = prefix[1:] + [word]
    return generated


def print_text(words):
    """print the list of strings words, ten words per output line."""
    for index in range(0, len(words), 10):
        print(" ".join(words[index:index + 10]))


def main():
    """reads inputs, build a hash table, and print generated text."""
    filename = input()
    table_size = int(input())
    prefix_size = int(input())
    word_count = int(input())
    if prefix_size < 1:
        print("ERROR: specified prefix size is less than one")
        sys.exit(0)
    if word_count < 1:
        print("ERROR: specified size of the generated text is less than one")
        sys.exit(0)
    infile = open(filename)
    words = infile.read().split()
    infile.close()
    random.seed(SEED)
    table = Hashtable(table_size)
    build_table(words, table, prefix_size)
    generated = generate_text(table, prefix_size, word_count)
    print_text(generated)


main()
