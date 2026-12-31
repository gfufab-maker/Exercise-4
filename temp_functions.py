def temp_classifier(temp_celsius):
    """Function takes the temp. in Celcius and analyze its class
    0 is less then -2; 1 is more then -2 and less then +2
    2 is more then +2 and less then +15: 3 is more then +15"""
    if temp_celsius < -2: return 0
    elif -2 <= temp_celsius < 2: return 1
    elif 2 <= temp_celsius < 15: return 2
    else: return 3

def fahr_to_celsius(temp_fahrenheit):
    """function takes temp. in Farenheits and return temp. in Celsius"""
    return (temp_fahrenheit - 32) / 1.8