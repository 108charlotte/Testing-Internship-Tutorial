# creates a container from a base image with python installed
FROM python:3.11-slim

# sets the working directory of the container
WORKDIR /app

# copies the requirements file to the working directory (/app)
COPY requirements.txt .

# installs requirements
RUN apt-get update && \
    apt-get install -y --no-install-recommends postgresql-client libpq-dev && \
    pip install --no-cache-dir -r requirements.txt && \
    apt-get purge -y libpq-dev && \
    apt-get autoremove -y && \
    rm -rf /var/lib/apt/lists/*

# copies everything else in "backend" to the working directory
COPY . .

# runs a command to create and migrate models to the SQL database and start the Django app on port 8000
CMD ["sh", "-c", "python manage.py makemigrations && python manage.py migrate && python manage.py runserver 0.0.0.0:8000"]