
# EJERCICIO 1 MODULARIZACION Y FUNCIONES

# FUNCION 1
# Se definen las variables para la funcion de retorno diario

def calcular_retorno_diario(precio_actual, precio_anterior):
    
# Se calcula el retorno porcentual basado en el precio actual y anterior.

    retorno = ((precio_actual - precio_anterior) / precio_anterior) * 100
    
# Se informa el valor numérico para que el Notebook lo use
    return retorno


# FUNCION 2
# Se categoriza el Riesgo o la volatilidad

def categorizar_volatilidad(desviacion_estandar):

# Se determina el nivel de riesgo según la desviación estándar.

    try:
        if desviacion_estandar != desviacion_estandar or desviacion_estandar == 0:
            return float('nan')

        elif desviacion_estandar < 0.02:
            return "Baja"

        elif 0.02 <= desviacion_estandar <= 0.05:
            return "Media"

        else:
            return "Alta"

    except:
        return float('nan')
