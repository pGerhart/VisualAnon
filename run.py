from src.app import create_app
from src.models import AnonForm, Country, District, Height
import os
env_name = os.getenv('FLASK_ENV')
app = create_app(env_name)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
