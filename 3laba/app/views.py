from datetime import datetime
from django.shortcuts import render, redirect
from django.http import HttpRequest
from .forms import FeedbackForm
from django.contrib.auth.forms import UserCreationForm 
from django.contrib.auth import authenticate, login, logout
from .models import Blog
from .forms import BlogForm

def newpost(request):
    if request.method == "POST":
        form = BlogForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('blog')
    else:
        form = BlogForm()
    
    return render(request, 'app/newpost.html', {
        'form': form,
        'title': 'Новая статья',
        'year': datetime.now().year,
    })

def home(request):
    return render(request, 'app/index.html', {
        'title': 'Главная',
        'year': datetime.now().year,
    })

def about(request):
    return render(request, 'app/about.html', {
        'title': 'О магазине',
        'year': datetime.now().year,
    })

def links(request):
    return render(request, 'app/links.html', {
        'title': 'Полезные ссылки',
        'year': datetime.now().year,
    })

def pool(request):
    # Словарь, который будет передан в шаблон
    context = {
        'title': 'Обратная связь',
        'year': datetime.now().year,
        'form_success': False,  # Флаг: показывать форму или благодарность
        'feedback_data': {},     # Данные для отображения после отправки
    }
    
    # Если данные отправлены методом POST
    if request.method == 'POST':
        # Создаём объект формы с данными из запроса
        form = FeedbackForm(request.POST)
        
        # Проверяем валидность данных
        if form.is_valid():
            # Получаем данные из cleaned_data
            cleaned_data = form.cleaned_data
            
            # Преобразуем оценку в текстовый вид
            rating_text = {
                '5': 'Отлично (5)',
                '4': 'Хорошо (4)',
                '3': 'Удовлетворительно (3)',
                '2': 'Плохо (2)',
                '1': 'Ужасно (1)',
            }.get(cleaned_data.get('rating'), 'Не указано')
            
            # Преобразуем how_found в текстовый вид
            how_found_text = {
                'search': 'Поисковая система (Яндекс, Google)',
                'social': 'Социальные сети',
                'friends': 'Рекомендация друзей',
                'ad': 'Реклама',
                'other': 'Другое',
            }.get(cleaned_data.get('how_found'), 'Не указано')
            
            # Преобразуем likes (список выбранных значений) в понятные названия
            likes_dict = {
                'assortment': 'Ассортимент товаров',
                'price': 'Цены',
                'delivery': 'Быстрая доставка',
                'support': 'Поддержка клиентов',
                'design': 'Дизайн сайта',
            }
            likes_text = [likes_dict.get(item, item) for item in cleaned_data.get('likes', [])]
            
            # Формируем данные для отображения
            context['feedback_data'] = {
                'name': cleaned_data.get('name', ''),
                'email': cleaned_data.get('email', ''),
                'rating': rating_text,
                'likes': likes_text if likes_text else ['Ничего не выбрано'],
                'how_found': how_found_text,
                'visits_count': cleaned_data.get('visits_count', 0),
                'comments': cleaned_data.get('comments', 'Не оставлено'),
            }
            context['form_success'] = True
            context['form'] = None
        else:
            # Данные не прошли валидацию — показываем форму с ошибками
            context['form'] = form
            context['form_success'] = False
    else:
        # GET-запрос — показываем пустую форму
        context['form'] = FeedbackForm()
        context['form_success'] = False
    
    return render(request, 'app/pool.html', context)

# МЕТОД РЕГИСТРАЦИИ
def registration(request):
    """Страница регистрации нового пользователя"""
    if request.method == "POST":
        regform = UserCreationForm(request.POST)
        if regform.is_valid():
            reg_f = regform.save(commit=False)
            reg_f.is_staff = False      # не админ
            reg_f.is_active = True       # активный
            reg_f.is_superuser = False   # не суперпользователь
            reg_f.date_joined = datetime.now()
            reg_f.last_login = datetime.now()
            reg_f.save()
            return redirect('home')      # после регистрации на главную
    else:
        regform = UserCreationForm()
    
    return render(request, 'app/registration.html', {
        'regform': regform,
        'title': 'Регистрация',
        'year': datetime.now().year,
    })

# МЕТОД ВХОДА
def login_view(request):
    """Страница входа пользователя"""
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'app/login.html', {
                'error': 'Неверное имя пользователя или пароль',
                'title': 'Вход',
                'year': datetime.now().year,
            })
    else:
        return render(request, 'app/login.html', {
            'title': 'Вход',
            'year': datetime.now().year,
        })

def logout_view(request):
    """Выход пользователя"""
    logout(request)
    return redirect('home')

def blog(request):
    """Страница со списком статей блога"""
    posts = Blog.objects.all()  # Запрос на выбор всех статей
    return render(request, 'app/blog.html', {
        'title': 'Блог',
        'posts': posts,
        'year': datetime.now().year,
    })

def blogpost(request, parametr):
    """Страница конкретной статьи блога"""
    post_1 = Blog.objects.get(id=parametr)  # Запрос на выбор статьи по id
    return render(request, 'app/blogpost.html', {
        'post_1': post_1,
        'year': datetime.now().year,
    })

def videopost(request):
    return render(request, 'app/videopost.html', {
        'title': 'Видео',
        'year': datetime.now().year,
    })