# Sugerencias desde el juego (`/sugerencia`)

Mod solo de servidor. Lo compila la Action «Compilar mod de sugerencias» cada vez que cambia esta carpeta, y deja el jar en `extra/mods-servidor/`; Hiperfoco Sync lo instala en el servidor.

| Comando | Quién | Qué hace |
| --- | --- | --- |
| `/sugerencia <idea>` | todos | Guarda la idea (máx. 300 caracteres, una cada 60 s) y la envía a la página web y a Discord si están configurados |
| `/sugerencias` | ops | Muestra las 10 últimas |

Todas quedan guardadas en el servidor en `sugerencias/sugerencias.jsonl`, aunque no configures nada más.

## Página web (gratis, con Google Sheets)

1. Crea una hoja de cálculo en Google Drive y abre **Extensiones > Apps Script**.
2. Pega `pagina-web.gs` y cambia `CLAVE` por una palabra secreta.
3. **Implementar > Nueva implementación > Aplicación web**, «Ejecutar como: Yo», «Acceso: Cualquier usuario». Copia la URL `/exec`: esa es la página pública.
4. En el servidor (DatHost, administrador de archivos) edita `config/hiperfoco-sugerencias.json`:

```json
{
  "url_web": "https://script.google.com/macros/s/.../exec",
  "clave": "la misma palabra secreta",
  "discord_webhook": "",
  "espera_segundos": 60,
  "largo_maximo": 300
}
```

5. Reinicia el servidor.

Para moderar, cambia la columna **Estado** de la hoja (Nueva, En revisión, Aceptada, Hecha, Rechazada): la página lo muestra con colores.

Discord (opcional): en el canal, Editar canal > Integraciones > Webhooks > Nuevo webhook > Copiar URL, y pégala en `discord_webhook`.

La URL y la clave van solo en el servidor, nunca en este repositorio, que es público.
