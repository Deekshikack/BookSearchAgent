
BOOKS = {

    "atomic habits": {

        "title": "Atomic Habits",
        "author": "James Clear",
        "year": "2018",
        "edition": "1st Edition",
        "genre": "Self Help",

        "description":
        "Atomic Habits explains how small daily improvements lead to remarkable long-term results."
    },


    "rich dad poor dad": {

        "title": "Rich Dad Poor Dad",
        "author": "Robert T. Kiyosaki",
        "year": "1997",
        "edition": "1st Edition",
        "genre": "Finance",

        "description":
        "The book teaches financial literacy, investing and wealth creation."
    },


    "ikigai": {

        "title": "Ikigai",
        "author": "Hector Garcia",
        "year": "2016",
        "edition": "1st Edition",
        "genre": "Self Help",

        "description":
        "Ikigai explores the Japanese concept of purpose and meaning in life."
    }

}


def book_search(query):

    query = query.lower().strip()


    for key in BOOKS:

        if key in query:

            b = BOOKS[key]

            return f"""
Title       : {b['title']}

Author      : {b['author']}

Published   : {b['year']}

Edition     : {b['edition']}

Genre       : {b['genre']}

Description : {b['description']}
"""


    return "Book not found."