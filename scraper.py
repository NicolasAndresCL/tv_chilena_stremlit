import requests
from bs4 import BeautifulSoup
import urllib.parse

def get_channels_data():
    base_url = "https://www.refnet.cl/"
    url = "https://www.refnet.cl/tvonline.html" 
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }

    # Diccionario para que los nombres se vean profesionales
    name_fixer = {
        "TVN": "TVN Chile",
        "CHILEVISION": "Chilevisión",
        "CANAL13": "Canal 13",
        "CANAL13C": "13C",
        "MEGA": "Mega",
        "NTV": "NTV",
        "UCV": "UCV TV",
        "TVMAS": "TV+",
        "STGO": "STGO TV",
        "UCHILE": "Uchile TV",
        "BIOBIO": "BioBio TV",
        "ARICA": "Arica TV",
        "CONTIVISION": "Contivisión",
        "TV9": "TV9 BioBio",
        "CANAL5": "Canal 5 Puerto Montt",
        "OSORNOTV": "Osorno TV+",
        "CHILOTE": "Canal Chilote",
        "TVSENADO": "TV Senado",
        "CAMARA": "TV Cámara"
    }

    try:
        response = requests.get(url, headers=headers, timeout=15)
        response.encoding = 'iso-8859-1' 
        soup = BeautifulSoup(response.text, 'html.parser')
        
        content_div = soup.find('div', class_='content')
        search_area = content_div if content_div else soup.body
        
        channels = []
        for link in search_area.find_all('a', href=True):
            img = link.find('img')
            if img and 'src' in img.attrs:
                # Extraer ID del nombre del archivo (ej: images/tvn.png -> TVN)
                raw_id = img['src'].split('/')[-1].split('.')[0].upper()
                
                # Limpiar el ID (quitar números de versión o sufijos)
                clean_id = ''.join([i for i in raw_id if not i.isdigit()])
                
                # Obtener nombre bonito del diccionario o usar el ID por defecto
                channel_name = name_fixer.get(clean_id, clean_id)
                
                # Evitar basura que no sea canal
                if any(x in clean_id.lower() for x in ['inicio', 'computacion', 'logo', 'banner']):
                    continue

                channels.append({
                    "name": channel_name,
                    "url": link['href'],
                    "logo": urllib.parse.urljoin(base_url, img['src'])
                })
        
        return channels
    except Exception as e:
        print(f"Error en Scraper: {e}")
        return []