


"""
Vamos a realizar un programa que nos va a decir la nota promedio de un alumno en todo el cuatrimestre.
Dentro del cuatrimestre son 4 examenes y luego un examen final.
La aprobación del cuatrimestre es con nota 6 o mayor de promedio.
Y si el alumno tiene aprobada la cursada (es decir, obtuvo seis o más de 6 de promedio en sus 4 examenes, rinde el examen final)
Si el alumno tiene aprobada la cursada y el examen final, entonces el alumno aprobó la materia.

Entonces el programa debe preguntar por la nota de cada examen.
En función de las respuestas, primero debe avisar el promedio de las 4 notas de los examenes.
En caso de que el promedio sea mayor o igual a 6, debe avisar que el alumno tiene aprobada la cursada.
En caso de que el promedio sea menor a 6, debe avisar que el alumno no tiene aprobada la cursada.
Luego preguntar por nota del final (en caso de que haya aprobado la cursada), si es mayor o igual a 6, debe avisar que el alumno aprobó la materia.
En caso de que sea menor a 6, debe avisar que el alumno no aprobó el final de la materia, y puede rendir recuperatorio.



"""











nota_1 = int(input("Ingrese su primer nota: "))
nota_2 = int(input("Ingrese su segunda nota: "))
nota_3 = int(input("Ingrese su tercer nota: "))
nota_4 = int(input("Ingrese su cuarta nota: "))

promedio_notas = (nota_1 + nota_2 + nota_3 + nota_4) / 4



if promedio_notas > 6:
    print("El alumno aprobó la cursada")
    nota_final = int(input("Ingrese la nota del examen final: "))
else:
    print("El alumno no aprobó la cursada, debe recursar...")

if promedio_notas > 6 and nota_final >= 6:
    print("El alumno aprobó la materia.")
else:
    print("El alumno no aprobó el final de la materia, puede rendir recuperatorio.")
