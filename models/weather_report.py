from odoo import models, fields, api 
import requests 

class WeatherReport(models.Model):
    _name = 'weather.report'
    _description = 'Reporte de Clima'
    
    nom = fields.Char(string='Ciudad', required=True)
    lat = fields.Float(string='Latitud', digits=(10,7))
    longi = fields.Float(string='Longitud', digits=(10,7))
    
    temp = fields.Float(string='Temperatura (°C)', readonly=True)
    viento = fields.Float(string='Velocidad del viento (km/h)', readonly=True)
    fecha_recuperacion = fields.Datetime(string='Ultima Actialización', readonly=True)
    
    def action_get_weather(self):
        for record in self:
            url = f"https://api.open-meteo.com/v1/forecast?latitude={record.lat}&longitude={record.longi}&current=temperature_2m,wind_speed_10m"
            
            respuesta = requests.get (url)
            
            if respuesta.status_code == 200:
                datos_json = respuesta.json()
                actual = datos_json.get('current', {})
                record.write({
                    'temp': actual.get('temperature_2m'),
                    'viento': actual.get('wind_speed_10m'),
                    'fecha_recuperacion': fields.Datetime.now(),               })