FROM python:3.8-slim-buster
COPY ./requirements.txt /app/requirements.txt
WORKDIR /app
RUN pip3 install -r requirements.txt
RUN pip3 install -U flask-cors
COPY ./src /app
CMD [ "python3", "-m", "flask", "run", "--host=0.0.0.0" ]
EXPOSE 100
