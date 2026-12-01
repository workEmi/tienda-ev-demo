# E&V · Tienda y subastas · Demo

Demo estática preparada para [GitHub Pages](https://workemi.github.io/tienda-ev-demo/).
No procesa compras ni pujas, no guarda datos, no envía correos y no utiliza APIs externas.

## Recorrido

La portada permite entrar como visitante, cliente o administrador. Son capturas independientes: **no necesitas credenciales** y navegar entre ellas no inicia una sesión real.

| Sección | Rutas |
| --- | --- |
| Portada | `/` |
| Tienda | `/inicio/`, `/coleccion/`, `/producto/sudadera-origen/` |
| Subastas | `/subastas/`, `/subastas/1/` (YO con cola), `/subastas/2/` (pujas), `/subastas/3/` (Cómpralo ya), `/subastas/4/` (finalizada) |
| Bolsa y acceso | `/carrito/`, `/ingresar/`, `/registro/` |
| Cliente | `/cuenta/`, `/mis-ganadas/`, `/cliente/subasta-ganando/` («Vas ganando») |
| Administración | `/admin/`, `/admin/subastas/`, `/admin/subastas/nueva/`, `/admin/envios/`, `/admin/seguridad/`, `/admin/estudio/`, `/admin/estudio/1/` |
| Categorías | `/categoria/sudaderas/`, `/categoria/modelos-especiales/`, `/categoria/disenos-unicos/`, `/categoria/playeras/`, `/categoria/playeras-oversized/` |
| Información | `/informacion/nosotros/`, `/informacion/contacto/`, `/informacion/preguntas/`, `/informacion/envios/`, `/informacion/cambios/`, `/informacion/devoluciones/`, `/informacion/privacidad/` |

**34 páginas**, todas con rutas de carpeta e `index.html`. Los enlaces son relativos a esta distribución; no requieren un dominio propio ni un servidor PHP.

## Qué está simulado

- Formularios, envío de archivos, compras, pujas, registro, login y administración están deshabilitados. Muestran: **«Demo: esta acción está deshabilitada»**.
- Estados, importes, cola YO y cuentas regresivas son una fotografía del momento de captura; no se actualizan. La subasta finalizada muestra el turno de pago del ganador ficticio.
- La bolsa contiene una prenda de muestra. El cliente tiene una subasta ganada y aparece ganando otra activa.
- El editor de diseño conserva la interfaz y una imagen del lienzo renderizado. No permite editar, guardar ni generar imágenes con IA.
- Los enlaces a pantallas no incluidas en este recorrido muestran el mismo aviso, en vez de apuntar a un backend o producir un 404. Las selecciones y filtros no consultan datos nuevos.
- La tarjeta de lealtad no contiene un QR utilizable. No introduzcas datos personales ni contraseñas reales.

El JavaScript original y el polling fueron retirados. `demo.js` solo intercepta acciones y controla el menú móvil. La política CSP impide conexiones de red desde scripts y envíos de formularios. No hay PHP, SQL, configuración, cookies de sesión, tokens, correos de usuarios ni secretos en esta distribución.

## Procedencia

HTML generado por una copia local de `workEmi/tienda-E-V`, **`origin/main` en `039f71e`**, con PHP 8.2 y MariaDB locales. Se utilizó una base nueva, aislada, con usuarios y direcciones ficticios; no se exportó la base de una tienda real. Las cuatro subastas se crearon y participaron mediante el motor original antes de capturarlas con Chrome headless.

Las ilustraciones, estilos y tipografías proceden de los assets del proyecto original. Son imágenes ilustrativas, no fotografías de mercancía a la venta. Las licencias de las fuentes se conservan en `assets/fonts/`.

## Probar bajo la subruta de Pages

Desde esta carpeta, crea un directorio hermano de previsualización y un enlace con el nombre de destino:

```sh
mkdir -p ../tienda-ev-demo-preview
ln -s ../tienda-ev-demo-build ../tienda-ev-demo-preview/tienda-ev-demo
python3 -m http.server 8000 --bind 127.0.0.1 --directory ../tienda-ev-demo-preview
```

Abre `http://127.0.0.1:8000/tienda-ev-demo/`. En otra terminal:

```sh
python3 check_links.py http://127.0.0.1:8000/tienda-ev-demo/
```

El comprobador recorre HTML, imágenes, CSS, fuentes, JavaScript y fragmentos; falla si encuentra errores HTTP o enlaces que salen de la subruta. Solo requiere Python 3.

## Publicar cuando exista el repositorio

Esta entrega no tiene remoto ni se ha subido. Cuando se cree `workEmi/tienda-ev-demo`, publica el contenido de la rama `main` y selecciona **Settings → Pages → Deploy from a branch → main / (root)**. `.nojekyll` evita el procesamiento de Jekyll. No se necesita configurar secretos ni un workflow.
