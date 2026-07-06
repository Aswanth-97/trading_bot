from dotenv import load_dotenv
import os 

load_dotenv()

API_KEY=os.getenv('API_KEY')
SECRET_KEY=os.getenv('SECRET_KEY')
BASE_URL=os.getenv('BASE_URL')

