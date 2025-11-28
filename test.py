from main import BooksCollector

class TestBooksCollector:

    def test_add_new_book_successful_add_two_books(self, collector):
        collector.add_new_book('Гордый зомби')
        collector.add_new_book('Дикие коты')
        assert len(collector.books_genre) == 5

    def test_add_new_book_unsuccessful_add_long_name_books(self, collector):
        collector.add_new_book('Что делать, если ты котЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭЭ')
        assert len(collector.books_genre) == 3

    def test_add_new_book_unsuccessful_add_empty_name_books(self, collector):
        collector.add_new_book('')
        assert len(collector.books_genre) == 3

    def test_set_book_genre_successful_add_book(self, collector):
        collector.set_book_genre('Гордость и предубеждение и зомби','Фантастика')
        assert collector.books_genre['Гордость и предубеждение и зомби'] == 'Фантастика'

    def test_set_book_genre_unsuccessful_set_book_genre(self, collector):
        collector.set_book_genre('Что делать, если ваш кот хочет вас убить','Романтика')
        assert collector.books_genre['Что делать, если ваш кот хочет вас убить'] != 'Романтика'

    def test_set_book_genre_second_unsuccessful_set_book_genre(self, collector):
        collector.set_book_genre('ЧЧЧто, ГГГде, КККогда','Детективы')
        assert 'ЧЧЧто, ГГГде, КККогда' not in collector.books_genre

    def test_get_book_genre_get_three_genre(self, collector):
        assert collector.get_book_genre('Гордость и предубеждение и зомби') == 'Ужасы'

    def test_get_books_with_specific_genre_successful_get_names_with_only_one_genre(self, collector):
        assert collector.get_books_with_specific_genre('Детективы') == \
        ['Что делать, если ваш кот хочет вас убить', 'Что, Где, Когда']

    def test_get_books_with_specific_genre_unsuccessful_get_name_with_not_existed_genre(self, collector):
        assert collector.get_books_with_specific_genre('Драммы') == [] 
    
    def test_get_books_with_specific_genre_unsuccessful_get_names_with_not_existed_book(self, collector):
        assert collector.get_books_with_specific_genre('Комедии') == [] 

    def test_get_books_genre_get_books_genre(self, collector):
        assert collector.get_books_genre() == {
        'Гордость и предубеждение и зомби':'Ужасы',
        'Что делать, если ваш кот хочет вас убить':'Детективы',
        'Что, Где, Когда': 'Детективы'
        }
    
    def test_get_books_for_children_get_books_without_genre_age_rating(self, collector):
        assert collector.get_books_for_children() == []
    
    def test_add_book_in_favorites_successful_add_book_in_favorites(self, collector):
        collector.add_book_in_favorites('Гордость и предубеждение и зомби')
        assert collector.favorites == [
            'Что, Где, Когда',
            'Что делать, если ваш кот хочет вас убить',
            'Гордость и предубеждение и зомби'
            ]
        
    def test_add_book_in_favorites_unsuccessful_add_not_existed_book_in_favorites(self, collector):
        collector.add_book_in_favorites('Чтооо, Гдеее, Когдааа')
        assert collector.favorites == [
            'Что, Где, Когда',
            'Что делать, если ваш кот хочет вас убить'
            ]
        
    def test_add_book_in_favorites_unsuccessful_add_copy_book_in_favorites(self, collector):
        collector.add_book_in_favorites('Что, Где, Когда')
        assert collector.favorites == [
            'Что, Где, Когда',
            'Что делать, если ваш кот хочет вас убить'
            ]

    def test_delete_book_from_favorites_successful_delete_book_from_favorites(self, collector):
        collector.delete_book_from_favorites('Что, Где, Когда')
        assert collector.favorites == ['Что делать, если ваш кот хочет вас убить']

    def test_delete_book_from_favorites_unsuccessful_delete_book_from_favorites(self, collector):
        collector.delete_book_from_favorites('Гордость и предубеждение и зомби')
        assert collector.favorites == ['Что, Где, Когда', 'Что делать, если ваш кот хочет вас убить']

    def test_get_list_of_favorites_books_get_list_of_favorites_books(self, collector):
        assert collector.get_list_of_favorites_books() == [
            'Что, Где, Когда',
            'Что делать, если ваш кот хочет вас убить'
            ]
           