import json
import webbrowser as browser
from os import path
from random import choice, randint, seed


#TODO: make this customisable!
PREFIX_PATH = path.join('words', 'prefix.txt')
SUBJECT_PATH = path.join('words', 'subject-pronouns.txt')
VERB_PATH = path.join('words', 'verb.txt')
DETERMINER_PATH = path.join('words', 'determiner.txt')
OBJECT_PATH = path.join('words', 'object-noun.txt')

structure = [
    PREFIX_PATH,
    SUBJECT_PATH,
    VERB_PATH,
    DETERMINER_PATH,
    OBJECT_PATH
]


verbose = False

with open('engines.json') as file:
    prefixes = json.load(file)


def verbose_print(*args):
    if verbose:
        string = ' '.join(str(arg) for arg in args)
        print(string)
    else:
        return


def select_random_file_element(file_path: str) -> str:

    with open(file_path, 'r') as file:
        words = file.read().split('\n')

        return str(choice(words))


def generate_search_term(random_seed: int = -1) -> str:
    if random_seed != -1:
        verbose_print('Using user specified seed')
    else:
        random_seed = randint(0, 2 ** 31)
        verbose_print(f'Generated seed {random_seed}')

    seed(random_seed)

    phrase_list: list = []

    for file_path in structure:
        phrase = select_random_file_element(file_path)
        verbose_print(phrase)
        phrase_list.append(phrase)

    return ' '.join(phrase_list)  # assembles the list into a constant string


class Searcher:
    def __init__(self, engine: str):
        if not engine in prefixes.keys():
            raise KeyError('Unsupported search engine or engine not found in the json file')

        self.prefix = prefixes[engine]

    def search(self, term: str):
        return browser.open(self.prefix + term)

    def random_search(self):
        term = generate_search_term()
        verbose_print(term)

        self.search(term)

