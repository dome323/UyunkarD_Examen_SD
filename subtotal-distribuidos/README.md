# EXAMEN INTERCICLO DOMENICA UYUNKAR
## Subtotal distribuido
Se creo dos servicios HTTP: entrada recibe una solicitud con cantidad y precio unitario, y procesador calcula el subtotal como cantidad × precio y devuelve el resultado. Entrada debe solicitar el cálculo a procesador por HTTP y devolver la respuesta al cliente. Elija el lenguaje y las bibliotecas que conozca.

## Arquitectura

Cliente → `localhost:8083/subtotal` → entrada (`5000`) → HTTP `http://procesador:5001/calcular` → procesador → entrada → cliente.

Entrada recibe cantidad y precio por GET, valida que estén presentes y reenvía ambos parámetros por HTTP. Procesador valida los valores, multiplica cantidad por precio usando Decimal y devuelve JSON. Entrada reenvía la respuesta y el código HTTP. Compose crea una red por defecto y resuelve el nombre `procesador`. Solo entrada publica un puerto al host. `expose` documenta el puerto interno; no lo publica.

## Ejecutar 
docker compose up --build -d
docker compose ps

Para ver registros:
docker compose logs entrada procesador

## Pruebas

curl.exe -i "http://localhost:8083/subtotal?cantidad=3&precio=4"
curl.exe -i "http://localhost:8083/subtotal?cantidad=5&precio=2.5"
curl.exe -i "http://localhost:8083/subtotal?cantidad=-1&precio=4"
```

Resultados esperados: HTTP 200 con subtotal 12.0; HTTP 200 con subtotal 12.5; HTTP 400 para cantidad negativa. También se pueden abrir las dos primeras URL en un navegador. Cambie los parámetros de la URL para repetir la prueba. Cantidad debe ser entera y precio numérico no negativo; ambos limitados a 1000000.
```

## ¿por qué puede fallar y cómo lo corregiría?

Dentro de entrada, localhost se identifica al propio contenedor entrada y no al procesador. Por lo tanto, una llamada a localhost:5001 normalmente falla por conexión rechazada, porque ahí no escucha el procesador. Se corrige usando el nombre del servicio en Compose y su puerto interno: http://procesador:5001/calcular. No se necesita publicar el puerto 5001 al host. El cliente externo sí usa localhost:8083.

`depends_on` establece el orden de arranque, no garantiza disponibilidad HTTP; si el procesador aún no está listo o se detiene, entrada devuelve HTTP 502. Se puede repetir la petición cuando esté disponible.

## Pruebas



