
import json
import flask # GHOST: Usado mas não declarado!
from bs4 import BeautifulSoup # GHOST: bs4 usado mas não declarado!
import pandas as pd # Declarado e usado

def fetch_data():
    app = flask.Flask(__name__)
    df = pd.DataFrame()
    return app, df
