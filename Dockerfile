FROM python:3.11-slim

WORKDIR /app

# install minimal build tools and dependencies
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# copy project
COPY . .

# default command runs automated tests
CMD ["python", "auto_test.py"]
