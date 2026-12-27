import re,unicodedata
from num2words import num2words

def normalize(text: str, lang: str='en') -> str:
    text=re.sub(r'<think>.*?</think>', '', text, flags=re.S|re.I)
    text=re.sub(r'https?://\S+|www\.\S+', '', text)
    text=re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', text)
    text=re.sub(r'[`*#_~{}\[\]<>]', '', text)
    if lang != 'en':
        return ' '.join(''.join(c for c in text if unicodedata.category(c) not in ('So','Cf')).split())
    # Decimal digits individually, never parse float or round.
    def dec(m):
        a,b=m.group(1),m.group(2)
        return num2words(int(a))+' point '+' '.join(num2words(int(d)) for d in b)
    text=re.sub(r'(?<![\w.])(\d+)\.(\d+)(?!\d)',dec,text)
    text=re.sub(r'\b(\d+)(?:st|nd|rd|th)\b',lambda m:num2words(int(m.group(1)),to='ordinal'),text,flags=re.I)
    units={'mm':'millimeters','cm':'centimeters','km':'kilometers','kg':'kilograms','mg':'milligrams','ms':'milliseconds','hz':'hertz'}
    text=re.sub(r'\b(mm|cm|km|kg|mg|ms|hz)\b',lambda m:units[m.group().lower()],text,flags=re.I)
    text=text.replace('µm','micrometers').replace('μm','micrometers').replace('%',' percent').replace('°',' degrees').replace('&',' and ').replace('±',' plus or minus ').replace('=',' equals ')
    text=''.join(c for c in text if unicodedata.category(c) not in ('So','Cf') and c not in '\ufe0f\ufe0e[]{}()')
    return ' '.join(text.split())
