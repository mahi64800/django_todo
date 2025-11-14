from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY="exam-secret-key"
DEBUG=True
ALLOWED_HOSTS=["*"]
INSTALLED_APPS=[
 'django.contrib.contenttypes',
 'django.contrib.staticfiles',
 'todo',
]
MIDDLEWARE=[]
ROOT_URLCONF='django_app.urls'
TEMPLATES=[{
 'BACKEND':'django.template.backends.django.DjangoTemplates',
 'DIRS':[],
 'APP_DIRS':True,
 'OPTIONS':{},
}]
WSGI_APPLICATION='django_app.wsgi.application'
DATABASES={'default':{'ENGINE':'django.db.backends.sqlite3','NAME':BASE_DIR/'db.sqlite3'}}
STATIC_URL="/static/"
