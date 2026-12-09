class CelsiusSensor:
    def get_celsius(self) -> int | float:
        return 20

class FahrenheitAdapter:
    def __init__(self, sensor):
        self.sensor = sensor

    def get_fahrenheit(self) -> int | float:
        return self.sensor.get_celsius() * 9 / 5 + 32

celsius_temperature = CelsiusSensor().get_celsius()
screen_value = FahrenheitAdapter(CelsiusSensor()).get_fahrenheit()
print("Температура в градусах Цельсия с сенсора:", celsius_temperature, "°C")
print("На экране:", screen_value, "°F")
