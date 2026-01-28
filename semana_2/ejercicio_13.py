
def validar_escala(escala):
    while True:
        escala_pago = input(escala).upper()
        if escala_pago == 'A' or escala_pago == 'B' or escala_pago == 'C' or escala_pago == 'D':
            return escala_pago
        else:
            print("Debe ingresar una escala de pago valida(A, B, C, D)")
    
def validar_pago(cursos):
    while True:
        try:
            num = int(input(cursos))
            if num > 0:
                return num
            else:
                print("El número de cursos debe ser mayor a 0.")
        except ValueError:
            print("Error. Ingrese un número entero válido.")

def monto_total(esc, cantidad_curs):
    if esc == 'A':
        if cantidad_curs >= 1 and cantidad_curs <= 5:
            monto = 400
            pago_final = monto + cuota_fija
            return pago_final
        elif cantidad_curs <= 8:
            monto = 600
            pago_final = monto + cuota_fija
            return pago_final
        else:
            monto = 900
            pago_final = monto + cuota_fija
            return pago_final
    elif esc == 'B':
        if cantidad_curs >= 1 and cantidad_curs <= 3:
            monto = 350
            pago_final = monto + cuota_fija
            return pago_final
        elif cantidad_curs <= 7:
            monto = 500
            pago_final = monto + cuota_fija
            return pago_final
        else:
            monto = 700
            pago_final = monto + cuota_fija
            return pago_final
    elif esc == 'C':
        if cantidad_curs >= 1 and cantidad_curs <= 3:
            monto = 320
            pago_final = monto + cuota_fija
            return pago_final
        elif cantidad_curs <= 7:
            monto = 480
            pago_final = monto + cuota_fija
            return pago_final
        else:
            monto = 685
            pago_final = monto + cuota_fija
            return pago_final
    else:
        if cantidad_curs >= 1 and cantidad_curs <= 4:
            monto = 310
            pago_final = monto + cuota_fija
            return pago_final
        elif cantidad_curs <= 8:
            monto = 475
            pago_final = monto + cuota_fija
            return pago_final
        else:
            monto = 680
            pago_final = monto + cuota_fija
            return pago_final

if __name__ == "__main__":
    cuota_fija = 350
    escala = validar_escala("Ingresa la escala de pago: ")
    num_cursos = validar_pago("Ingrese el numero de cursos: ")
    pago = monto_total(escala, num_cursos)

    print(f"El pago final en la escala: {escala} con el numero de cursos: {num_cursos} seria de: {pago}")
