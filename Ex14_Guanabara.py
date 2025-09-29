celcius = float(input('Digite a temperaura em °C:'.strip()))
conversao_F = celcius * 1.8 
conversao_F = conversao_F + 32
conversao_K = celcius + 273.15

print(f'{celcius}°C em fahrenheit fica {conversao_F}°F, em Kelvin fica {conversao_K}K')

#outra forma de fazer

celcius = float(input('Digite a temperaura em °C:'.strip()))
conversao = (celcius * 1.8) + 32
conversao_K = celcius + 273.15

print(f'{celcius}°C em fahrenheit fica {conversao}°F, em Kelvin fica {conversao_K}K')


# chat gpt: sugestão

# conversao_F = (
#     celcius * 1.8
#     + 32
# )

