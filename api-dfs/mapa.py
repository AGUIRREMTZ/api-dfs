# mapa.py
CONEXIONES = {
    'JILOYORK': {'CDMX': 125, 'QRO': 513},
    'MORELOS': {'QRO': 524},
    'CDMX': {'JILOYORK': 125, 'QRO': 423, 'HGO': 491},
    'HGO': {'CDMX': 491, 'QRO': 356, 'MEXICALI': 309, 'MTY': 346},
    'QRO': {'MORELOS': 524, 'SLP': 203, 'JILOYORK': 513, 'CDMX': 423, 'MTY': 603, 'HGO': 356, 'MEXICALI': 313, 'AGS': 599},
    'SLP': {'AGS': 390, 'QRO': 203},
    'AGS': {'QRO': 599, 'SLP': 390},
    'SONORA': {'QRO': 437, 'MEXICALI': 394},
    'MEXICALI': {'MTY': 296, 'HGO': 309, 'QRO': 313, 'SONORA': 394},
    'MTY': {'HGO': 346, 'QRO': 603, 'MEXICALI': 296}
}