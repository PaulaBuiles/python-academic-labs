import math

#f(x) = 4x^4 - 9x^2 + 1 enocntrar la solucion en los intervalos [0,1], y un error <5%

def funcion(xn):
    return (4 * math.pow(xn, 4)) - (9 * math.pow(xn, 2)) + 1


# Calculamos error permisible con las cifras significativas que nos indiquen
cifraSignificativa = 3
errorPermisible = (0.5 * math.pow(10, 2 - cifraSignificativa))
print("Error permisible = " + str(errorPermisible))
print("")
# Variable Xi que es donde inicia el intervalo
xi = 0
# Variable Xf que es donde finaliza el intervalo
xf = 1
# Variables a usar
error = 0
xr = 0
for i in range(100):

    print("Iteracion = " + str(i))
    print("Intervalo de la iteracion = [" + str(xi) + "," + str(xf) + "]")
    # Funciones f(xn)
    fxi = funcion(xi)
    print("Funcion f(xi) = " + str(fxi))
    fxf = funcion(xf)
    print("Funcion f(xf) = " + str(fxf))
    xr = xf - ((fxf * (xf - xi)) / (fxf - fxi))
    print("xr = " + str(xr))
    # Hallamos el error
    error = math.fabs(((xr - xi) / xr) * 100)
    print("Error = " + str(error))
    fxr = funcion(xr)
    if (fxr * fxi) > 0:
        xi = xr
    else:
        xf = xr
    print(" ")
    if error < errorPermisible:
        break
