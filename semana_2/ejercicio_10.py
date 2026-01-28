
frase = "2025 maravilloso el sostenible que sea un mundo un y"

# frase correcta = Que el 2025 sea un mundo maravilloso y sostenible 

nueva_frase = frase[31:34] + frase[16:19] + " " + frase[:5] + frase[35:38] + frase[38:42] + frase[42:48] + frase[5:17] + frase[-1] + frase[19:30]

print(nueva_frase)