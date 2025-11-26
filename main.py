from pyscript import display



weather_today = {
    'Location' : 'Manila',
    'Temperature_c' : '32',
    'Humidity' : '78',
    'Condition' : 'Sunny'
}

display(weather_today, target="output")

weather_today['Temperature'] = 'Cloudy'

display(weather_today, target="output")

weather_now = {
    'Weather' : 'Cloudy'
}

display(weather_now, target="output")

weather_today['Heat Index'] = '38'

display(weather_today, target="output")