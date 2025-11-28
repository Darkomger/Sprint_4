import pytest
from main import BooksCollector

@pytest.fixture
def collector():
    collector = BooksCollector()
    collector.books_genre = {
        'Гордость и предубеждение и зомби': 'Ужасы',
        'Что делать, если ваш кот хочет вас убить': 'Детективы',
        'Что, Где, Когда': 'Детективы'
    }
    collector.favorites = ['Что, Где, Когда', 'Что делать, если ваш кот хочет вас убить']
    return collector