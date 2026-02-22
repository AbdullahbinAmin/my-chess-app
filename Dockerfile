# Python ka base image (slim version taqay size chota rahay)
FROM python:3.12-slim

# Container kay andar working directory set karain
WORKDIR /app

# Requirements file copy karain aur libraries install karain
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Baki sara code container mein copy karain
COPY . .

# Port expose karain jis par app chalay gi
EXPOSE 8000

# App ko run karnay ki command
CMD ["sh", "-c", "python manage.py migrate && python manage.py runserver 0.0.0.0:8000"]