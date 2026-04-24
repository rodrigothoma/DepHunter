
import os
import sys
import requests # Declarado e usado (Apenas desatualizado)
from api.client import fetch_data

def main():
    print("Iniciando sistema...")
    fetch_data()

if __name__ == '__main__':
    main()
