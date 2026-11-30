# GameFinder

Contexto

Actualmente hay miles de videojuegos disponibles en diferentes plataformas, y todavía hay más por estrenarse. Muchos de estos cuentan con su género, estilo de juego y dificultad, por lo que puede resultar difícil escoger uno y muchas personas terminan consultando recomendaciones en internet o simplemente escogen los juegos que se encuentran en tendencia en ese momento.

Por esta razón, mi proyecto consiste en desarrollar un algoritmo que recomiende videojuegos de acuerdo con las preferencias de cada usuario. El programa tomará en cuenta características como el género, la plataforma, dificultad y duración del juego. A partir de las preferencias del jugador, el algoritmo comparará las opciones disponibles y seleccionará los videojuegos que obtengan la mayor puntuación según qué tanto coincidan con lo que el usuario está buscando.

Considero que este proyecto es interesante, ya que muchas veces al comprar juegos no nos fijamos en todas las opciones disponibles y normalmente escogemos las que están en tendencia, lo que por consecuencia nos limita de descubrir otras posibilidades. De igual forma, este proyecto nos permite demostrar cómo un algoritmo puede utilizar la información proporcionada para tomar una decisión y ofrecer recomendaciones personalizadas. Además, permite agregar nuevos videojuegos al catálogo y guardar las consultas realizadas para poder revisarlas posteriormente.

Se utiliza la biblioteca "os" de python para definir rutas de archivos y verificar su existencia.
Es necesario descargar "Juegos.txt" en la misma carpeta del codigo antes de ejecutar el programa.

Algoritmo:

1. Mostrar un menú principal con las opciones disponibles:
   - Consultar videojuegos.
   - Agregar un nuevo videojuego.
   - Consultar historial.

2. Si el usuario selecciona consultar videojuegos:
   - Leer los videojuegos disponibles en el "Juegos.txt".
   - Preguntar al usuario sus preferencias:
     - Género del videojuego.
     - Plataforma.
     - Nivel de dificultad.
     - Duración aproximada.
     - Número de semanas en las que desea terminar el videojuego.
   - Guardar las respuestas del usuario.
   - Comparar las características que busca el usuario con los videojuegos disponibles.
   - Asignar una puntuación a cada videojuego según las coincidencias: 3 puntos por plataforma, 3 por género, 2 por dificultad y 2 por duración.
   - Comparar las puntuaciones y seleccionar los videojuegos con la mejor puntuación.
   - Calcular las horas que el usuario deberá dedicar por semana para terminar cada videojuego recomendado.
   - Mostrar las recomendaciones obtenidas junto con su duración y las horas de juego necesarias por semana.
   - Preguntar si desea guardar la consulta en el historial.
   - Si la respuesta es "si", solicitar el nombre del usuario y guardar la información en el archivo correspondiente.
   - Guarda el historial en un nuevo archivo llamado "Historial.txt".

3. Si el usuario selecciona agregar un nuevo videojuego:
   - Solicitar el nombre del videojuego.
   - Preguntar su género, plataforma, dificultad y duración.
   - Guardar la información en el archivo de videojuegos para que esté disponible en futuras consultas.

4. Si el usuario selecciona consultar historial:
   - Verificar si existe un historial guardado.
   - Si existe, leer y mostrar las consultas anteriores.
   - Si no existe, informar al usuario que todavía no hay consultas guardadas.

5. Preguntar si desea regresar al menú principal.

6. Si la respuesta es "si", regresar al menú principal. Si la respuesta es "no", finalizar el programa.
