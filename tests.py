import pytest
from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_genre()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()

    def test_add_new_book_add_and_not_duplicate(self): 
        collector = BooksCollector()

        collector.add_new_book('Дюна')
        collector.add_new_book('Дюна')

        assert len(collector.get_books_genre()) == 1

    def test_add_new_book_invalid_length_not_added(self):
        collector = BooksCollector()
        long_name = 'А' * 41

        collector.add_new_book(long_name)

        assert long_name not in collector.books_genre

    def test_new_book_has_empty_genre(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')

        assert collector.get_book_genre('Дюна') == ''

    def test_set_book_genre_valid(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')
        
        collector.set_book_genre('Дюна', 'Фантастика')

        assert collector.get_book_genre('Дюна') == 'Фантастика'


    def test_set_book_genre_invalid(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')
        collector.set_book_genre('Дюна', 'Роман')

        assert collector.get_book_genre('Дюна') == 'Фантастика'

    @pytest.mark.parametrize(
    'name, genre',
    [
        ('Дюна', 'Фантастика'),
        ('Шерлок Холмс', 'Детективы'),
    ]
)
    
    def test_get_books_with_specific_genre(self, name, genre):
        collector = BooksCollector()

        collector.add_new_book(name)
        collector.add_new_book('Оно')

        collector.set_book_genre(name, genre)
        collector.set_book_genre('Оно', 'Ужасы')

        books = collector.get_books_with_specific_genre(genre)

        assert name in books
        assert 'Оно' not in books

    def test_get_books_genre_returns_dict(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')

        books = collector.get_books_genre()

        assert isinstance(books, dict)
        assert 'Дюна' in books

    def test_get_book_genre_returns_correct_genre(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')
        collector.set_book_genre('Дюна', 'Фантастика')

        assert collector.get_book_genre('Дюна') == 'Фантастика'

    def test_get_books_for_children_filters_age_rating(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')
        collector.add_new_book('Оно')

        collector.set_book_genre('Дюна', 'Фантастика')
        collector.set_book_genre('Оно', 'Ужасы')

        books = collector.get_books_for_children()

        assert 'Дюна' in books
        assert 'Оно' not in books

    def test_add_book_in_favorites(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')

        assert 'Дюна' in collector.get_list_of_favorites_books()

    def test_add_book_in_favorites_not_duplicate(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')
        collector.add_book_in_favorites('Дюна')

        favorites = collector.get_list_of_favorites_books()

        assert favorites.count('Дюна') == 1

    def test_delete_book_from_favorites(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')
        collector.delete_book_from_favorites('Дюна')

        assert 'Дюна' not in collector.get_list_of_favorites_books()

    def test_get_list_of_favorites_books_returns_list(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')

        favorites = collector.get_list_of_favorites_books()

        assert isinstance(favorites, list)
        assert 'Дюна' in favorites
