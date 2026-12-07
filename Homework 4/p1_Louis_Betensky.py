m = 2 ** 32
a = 22695477
c = 1

class RndSeq:
    def __init__(self, x0 : int, n : int) -> None:
        '''
        Initializes iterator class
        Takes starting seed value x0 and amount of generated nums n
        '''
        self.n = n
        self.x0 = x0
        self.i = 0

    def __iter__(self):
        '''
        iterator function simply returns itself to allow this to be an iterator
        '''
        return self

    def __next__(self) -> int:
        '''
        Next function to iterate through generating the random numbers
        stops iteration when the index reaches the n value.
        if the n value is less then the starting index of zero, this is never reached, allowing for the infinite gen required

        '''
        if self.i == self.n:
            raise StopIteration
        
        value = ((a * self.x0) + c) % m
        self.i += 1
        self.x0 = value
        return value



def rnd_gen(x0 : int, n : int):
    '''
    produces first n values in a random list of numbers
    similarly to the iterator class, i starts at 0 so infinite generation happens if the n is lower, as asked in the assignment
    '''
    i = 0

    while i != n:
        value = ((a * x0) + c) % m
        yield value
        x0 = value
        i += 1


def main() -> None:
    '''
    Main function that shows off results of both class and generator function
    '''
    print("Results for running my iterator class for 10 numbers with seed of 2 (RndSeq(2, 10)): \n", str([i for i in RndSeq(2, 10)]), "\n")
    print("Results for running my generator function for 10 numbers with seed of 2 (rnd_gen(2, 10)): \n", str([i for i in rnd_gen(2, 10)]), "\n")
    print("Louis Betensky")

main()