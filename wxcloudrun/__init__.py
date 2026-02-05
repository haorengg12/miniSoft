from flask import Flask
from wxcloudrun.views import init_views
import config

app = Flask(__name__)
app.config.from_object(config)

init_views(app)
