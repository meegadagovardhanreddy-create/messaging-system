from celery import Celery
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '.env'))

# RabbitMQ broker URL from .env file
broker = os.getenv('RABBITMQ_BROKER_URL', 'amqp://guest:guest@localhost:5672//')

# Create Celery instance
celery = Celery('messaging', broker=broker)
