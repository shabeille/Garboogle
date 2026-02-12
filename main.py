from time import sleep
import argparse
from searcher import Searcher
import searcher

def main():
    parser = argparse.ArgumentParser()

    parser.add_argument('iterations', type=int, default=1, nargs='?', help='Number of searches the program should perform')
    parser.add_argument('--infinite', action='store_true', help='Whether the program should perform searches infinitely. Overwrites the iterations flag')
    parser.add_argument('-e', '--engine', default='google', help='The search engine used. Must be present in engines.json')
    parser.add_argument('-i', '--interval', type=float, default=0.5, help='The time (sec) to sleep before searching again. Recommended as to not get rate limited. Defaults to 0.5')
    parser.add_argument('-v', '--verbose', action='store_true')

    args = parser.parse_args()

    search = Searcher(args.engine)
    searcher.verbose = args.verbose

    i: int = 0
    
    while i < args.iterations or args.infinite:
        i += 1

        search.random_search()
        sleep(args.interval)


if __name__ == '__main__':
    main()

    
    






