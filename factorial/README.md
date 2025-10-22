# Microservicio Factorial

Este microservicio está hecho en Flask.
Recibe un numero por la URL y devuelve un JSON con:

1. El número recibido
2. Su factorial
3. Si el factorial es “par” o “impar”
4. Si el numero es “par” o “impar”

## Cómo usarlo

- Instalar Flask("pip install flask")
- Ejecutar el programa ("python app.py")
- Abrir el navegador y escribir por ejemplo:

http://127.0.0.1:5000/factorial/5
Donde el "5" al final es el numero al cual vamos a hacerle los calculos

Respuesta:

{
  "numero": 5,
  "factorial": 120,
  "paridad_numero": "impar",
  "paridad_factorial": "par"
}

## Analisis
Si el servicio tuviera que comunicarse con otro microservicio que guarde el historial en una base de datos, se podría modificar agregando una función que despues de calcular el factorial, mande los datos por una peticion POST al otro servicio.
Uno se encarga de calcular y el otro de guardar el historial, manteniendo la idea de los microservicios, que es que sean separados.