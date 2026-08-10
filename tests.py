import pytest

from main import BooksCollector


class TestBooksCollector:

    def test_add_new_book_adds_book(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')

        assert 'Дюна' in collector.get_books_genre()

    @pytest.mark.parametrize(
        'book_name',
        [
            '',
            'А' * 41
        ]
    )
    def test_add_new_book_does_not_add_book_with_invalid_name_length(
        self,
        book_name
    ):
        collector = BooksCollector()

        collector.add_new_book(book_name)

        assert collector.get_books_genre() == {}

    def test_add_new_book_does_not_add_same_book_twice(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')
        collector.add_new_book('Дюна')

        assert len(collector.get_books_genre()) == 1

    def test_set_book_genre_sets_genre_for_existing_book(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')

        collector.set_book_genre('Дюна', 'Фантастика')

        assert collector.get_book_genre('Дюна') == 'Фантастика'

    def test_get_book_genre_returns_book_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')

        result = collector.get_book_genre('Оно')

        assert result == 'Ужасы'

    def test_get_books_with_specific_genre_returns_selected_books(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_new_book('Марсианин')
        collector.add_new_book('Оно')

        collector.set_book_genre('Дюна', 'Фантастика')
        collector.set_book_genre('Марсианин', 'Фантастика')
        collector.set_book_genre('Оно', 'Ужасы')

        result = collector.get_books_with_specific_genre('Фантастика')

        assert result == ['Дюна', 'Марсианин']

    def test_get_books_genre_returns_dictionary_of_books(self):
        collector = BooksCollector()
        collector.add_new_book('Шерлок Холмс')
        collector.set_book_genre(
            'Шерлок Холмс',
            'Детективы'
        )

        result = collector.get_books_genre()

        assert result == {
            'Шерлок Холмс': 'Детективы'
        }

    def test_get_books_for_children_excludes_age_rating_genres(self):
        collector = BooksCollector()
        collector.add_new_book('Винни-Пух')
        collector.add_new_book('Оно')
        collector.add_new_book('Шерлок Холмс')

        collector.set_book_genre(
            'Винни-Пух',
            'Мультфильмы'
        )
        collector.set_book_genre('Оно', 'Ужасы')
        collector.set_book_genre(
            'Шерлок Холмс',
            'Детективы'
        )

        result = collector.get_books_for_children()

        assert result == ['Винни-Пух']

    def test_add_book_in_favorites_adds_existing_book_once(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')

        collector.add_book_in_favorites('Дюна')
        collector.add_book_in_favorites('Дюна')

        assert collector.get_list_of_favorites_books() == ['Дюна']

    def test_delete_book_from_favorites_deletes_book(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')

        collector.delete_book_from_favorites('Дюна')

        assert collector.get_list_of_favorites_books() == []

    def test_get_list_of_favorites_books_returns_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Дюна')
        collector.add_new_book('Марсианин')

        collector.add_book_in_favorites('Дюна')
        collector.add_book_in_favorites('Марсианин')

        result = collector.get_list_of_favorites_books()

        assert result == ['Дюна', 'Марсианин']