import json
import string
import re
from nltk.stem import PorterStemmer

stemmer = PorterStemmer()


def search(title: str) -> list:

    with open("./data/movies.json", 'r', encoding='utf-8') as f:
        file_content = json.load(f)

    with open("./data/stopwords.txt", 'r', encoding='utf-8') as f:
        stop_words = f.read().splitlines()

    split_title = [x for x in title.lower().split() if x not in stop_words]
    split_title = [stemmer.stem(x) for x in split_title]

    punctuation_dict = {x: '' for x in string.punctuation}

    translation_table = str.maketrans(punctuation_dict)

    res = []

    stop_words_pattern = r'\b(?:' + '|'.join(
        map(re.escape, stop_words)) + r')\b'

    for movie in file_content['movies']:

        clean_movie_title = re.sub(
            stop_words_pattern, '',
            movie['title'], flags=re.IGNORECASE)
        # next we remove the punctuation from the title
        movie_title = clean_movie_title.translate(translation_table).lower()

        for title_word in split_title:
            if title_word in movie_title:
                res.append({'id': movie['id'], 'title': movie['title']})
                break
    return res
