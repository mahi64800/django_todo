# Linux Migration Instructions

## Move folder
```
/home/student/python_lab3
```

## Build & Run
```
docker build -t django_app .
docker run -d -p 8000:8000 --name django_container django_app
```
