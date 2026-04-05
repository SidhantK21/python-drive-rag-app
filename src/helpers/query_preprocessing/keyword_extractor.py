import re 

from src.utils.logger import logger
from src.helpers.query_preprocessing.stopwords import grammar_words


def convertQueryToWordsArray(input :str):
    words_array=input.split()
    return words_array 

def get_keywords(inputQuery: str ):

    try:
        words = convertQueryToWordsArray(inputQuery)
        lowercase_words=[word.lower() for word in words]

        cleaned_words=[re.sub(r'[^a-zA-Z0-9]','',word) for word in lowercase_words];
        non_empty_words = [word for word in cleaned_words if word]

        keywords = [word for word in non_empty_words if word not in grammar_words]

        logger.info("Cleaned the input query")


        return  {
            "success":True,
            "data":keywords
        }

    except Exception as e:

        logger.error(f"Error while cleaning the query input :{e}")

        return  {
            "success":False,
            "message":"Error occured while processing the query"
        }

if __name__ == "__main__":
    result = get_keywords("What are the best practices for database indexing?! $#@# ")
    print(result)