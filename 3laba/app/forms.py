from django import forms


from .models import Blog

class BlogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ['title', 'description', 'content', 'image']
        labels = {
            'title': 'Заголовок',
            'description': 'Краткое содержание',
            'content': 'Полное содержание',
            'image': 'Изображение',
        }

# Класс формы для отзывов пользователей
class FeedbackForm(forms.Form):
    # Поле "Имя" (обязательное, минимум 2 символа, максимум 50)
    name = forms.CharField(
        label='Ваше имя',
        max_length=50,
        min_length=2,
        required=True,
        error_messages={
            'required': 'Пожалуйста, укажите ваше имя',
            'min_length': 'Имя должно содержать не менее 2 символов',
            'max_length': 'Имя не может быть длиннее 50 символов'
        },
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Например: Иван'})
    )
    
    # Поле "Email" (обязательное, проверка на email)
    email = forms.EmailField(
        label='Email для ответа',
        required=True,
        error_messages={
            'required': 'Укажите ваш email',
            'invalid': 'Введите корректный email (например, name@example.com)'
        },
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'ivan@example.com'})
    )
    
    # Радиокнопки: общая оценка сайта
    rating = forms.ChoiceField(
        label='Как вы оцениваете наш сайт?',
        choices=[
            ('5', 'Отлично (5)'),
            ('4', 'Хорошо (4)'),
            ('3', 'Удовлетворительно (3)'),
            ('2', 'Плохо (2)'),
            ('1', 'Ужасно (1)'),
        ],
        widget=forms.RadioSelect(attrs={'class': 'radio-group'}),
        required=True,
        error_messages={'required': 'Пожалуйста, оцените сайт'}
    )
    
    # Флажки (множественный выбор): что понравилось
    likes = forms.MultipleChoiceField(
        label='Что вам понравилось? (можно выбрать несколько)',
        choices=[
            ('assortment', 'Ассортимент товаров'),
            ('price', 'Цены'),
            ('delivery', 'Быстрая доставка'),
            ('support', 'Поддержка клиентов'),
            ('design', 'Дизайн сайта'),
        ],
        required=False,
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'checkbox-group'})
    )
    
    # Выпадающий список: как узнали о нас
    how_found = forms.ChoiceField(
        label='Как вы узнали о нашем магазине?',
        choices=[
            ('', '-- Выберите вариант --'),
            ('search', 'Поисковая система (Яндекс, Google)'),
            ('social', 'Социальные сети'),
            ('friends', 'Рекомендация друзей'),
            ('ad', 'Реклама'),
            ('other', 'Другое'),
        ],
        required=True,
        error_messages={'required': 'Выберите, как вы узнали о нас'},
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    # Числовое поле: сколько раз посетили сайт
    visits_count = forms.IntegerField(
        label='Сколько раз вы посетили наш сайт?',
        min_value=1,
        max_value=100,
        required=True,
        error_messages={
            'required': 'Укажите количество посещений',
            'min_value': 'Значение должно быть не менее 1',
            'max_value': 'Значение должно быть не более 100',
            'invalid': 'Введите целое число'
        },
        widget=forms.NumberInput(attrs={'class': 'form-control'})
    )
    
    # Текстовое поле (блок ввода текста): пожелания и комментарии
    comments = forms.CharField(
        label='Ваши пожелания и комментарии',
        required=False,
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 5,
            'placeholder': 'Расскажите, что можно улучшить, или поделитесь впечатлениями...'
        })
    )
    
    # Флажок согласия на обработку данных
    consent = forms.BooleanField(
        label='Я согласен на обработку моих персональных данных',
        required=True,
        error_messages={'required': 'Необходимо согласие на обработку данных'},
        widget=forms.CheckboxInput(attrs={'class': 'form-check-input'})
    )

