# Django To-Do App (Docker + Windows + Linux Migration)

This project is created for exam demonstration.

## Windows Commands
```
cd C:\python_lab3
docker build -t django_app .
docker run -d -p 8000:8000 --name django_container django_app
```

## Linux Commands
```
cd /home/student/python_lab3
docker build -t django_app .
docker run -d -p 8000:8000 --name django_container django_app
```
