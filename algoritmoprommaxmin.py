A= int(input("Ingresa A: "))
B= int(input("Ingresa B: "))
C= int(input("Ingresa C: "))
suma = A + B + C
promedio = suma / 3
if A >= B:
    if A >= C:
        print(f"El número más alto es {A}")
elif B >= C:
    if B >=C:
        print(f"El número más alto es {B}")
elif C >= B:
    if C >= A:
        print(f"El número más alto es {C}")
print(f"La suma es: {suma}")
print(f"La promedio es: {promedio}")