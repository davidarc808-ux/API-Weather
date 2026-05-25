{
    'name': 'Clima Open-Meteo API' ,
    'version': '1.0',
    'category': 'Tools',
    'summary': 'Consumo de API Open-Meteo para temperatura y viento',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/weather_view.xml',
    ],
    'installable': True,
    'application': True,
}