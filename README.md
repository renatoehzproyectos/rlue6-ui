# Rocket League UE6 — UI Recreation

Proyecto web estático listo para GitHub + Vercel. La interfaz usa las cuatro capturas rectificadas incluidas en la biblioteca como referencias visuales principales, evitando reconstruir por imaginación los detalles que no están respaldados por el material.

## Desplegar en Vercel

1. Descomprime este ZIP en la raíz del repositorio GitHub (los archivos `index.html`, `package.json` y `vercel.json` deben quedar en la raíz).
2. Sube/commitea los cambios a la rama `main`.
3. En Vercel importa el repositorio.
4. Configuración:
   - Framework Preset: **Other**
   - Build Command: `npm run build`
   - Output Directory: `dist`
   - Install Command: `npm install` (no hay dependencias externas)
5. Deploy.

También funciona como web estática abriendo `index.html` mediante un servidor local. No requiere API keys.

## Navegación

- Menú: PLAY lleva al selector; GARAGE lleva al garaje.
- Selector: cada tarjeta lleva a la referencia de gameplay.
- Pestañas superiores: cambian directamente entre las cuatro referencias.
- Assets: catálogo visual de los SVG que existen en la biblioteca.
- Teclas 1–4: cambiar entre las cuatro pantallas.

## Qué contiene

- `public/references/`: capturas rectificadas usadas en la web.
- `public/assets-manifest.json`: índice de assets SVG.
- `library/`: biblioteca original entregada en el ZIP de entrada, sin eliminar sus especificaciones, assets, capturas, informes ni herramientas.

## Límite de fidelidad

La imagen de cada pantalla es la captura de referencia real incluida en la biblioteca, no una recreación vectorial nueva. Esto conserva los píxeles disponibles en la fuente. El informe de la biblioteca advierte que la confianza global es 0,36/1, que la geometría fue estimada con un error aproximado de ±15–30 px a 1080p y que faltan fuentes, paneles, botones y evidencia de varias pantallas. Por tanto, esta entrega es una visualización fiel de las referencias existentes y una base navegable, no una afirmación de que toda la UI de UE6 esté reconstruida o verificada píxel por píxel.
