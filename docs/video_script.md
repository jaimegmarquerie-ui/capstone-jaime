# Grabación de reserva · `demo_video.mp4` · unos 2 minutos, sin sonido

**Ya está hecha:** `demo_video.mp4`, en la carpeta del proyecto. Dura 2:18 y no tiene sonido.
- **Parte 1 (prueba de concepto), desde 0:00:** tus capturas reales de n8n, LangSmith y la ejecución real con Gemini.
- **Parte 2 (MVP), desde 1:17:** una captura de pantalla de la app en directo, hecha por Claude el 4/12 a las 10:36 en tu portátil. Se ve case_04, los rojos, la página 19, el botón bloqueado, los rojos marcados como revisados y el botón activo. Las instrucciones de abajo solo sirven si quieres grabar una versión en movimiento de tu pantalla.

**En la presentación, las dos demos van como vídeos dentro de las diapositivas 5 y 11:** se ponen solos y no hay que pulsar nada. `demo_video.mp4` es la copia completa por si acaso. La guía pide tenerla: *"Have a backup recording. A live failure with no fallback costs you the easiest points."* Es la misma demo que harás en directo, grabada antes, sin sonido.
- **Parte 1:** prueba de concepto (n8n + LangSmith).
- **Parte 2:** MVP (la app).

Si algo falla en directo, di *"Let me show you the same run in this short recording"*, ponla y lee la sección **Plan B** del guion (`docs/presentation_script.md`): tiene la frase exacta para cada plano.

**Regla de oro:** durante la grabación **no se hace ninguna llamada nueva a la IA**:
- En la app usas el modo **"Resultados guardados"**.
- En n8n, el flujo no tiene ninguna llamada a la IA: ejecutarlo es gratis.
- En LangSmith solo miras.

Así no gastas nada y el resultado es siempre el mismo.

---

## A. Preparar (10 min)

1. **Terminal de VS Code** (dentro de `capstone-jaime`): `streamlit run mvp/app.py`. Se abre la app en `localhost:8501`.
2. **En la app:** caso **case_04**, modo **"Resultados guardados"**, fecha de llegada **04/12/2026**. Comprueba que arriba pone *"Resultado de una ejecución real con gemini-flash-latest"*, **5** verificados, **2** a revisar y el aviso **URGENTE**.
3. **Una sola ventana de Chrome con 3 pestañas, en este orden:**
   - **Pestaña 1 – n8n:** tu flujo abierto. Pulsa el botón negro **"Execute"** (abajo en el centro): no llama a la IA (su paso de IA es la respuesta fija) y no cuesta nada.
     - Si n8n no arranca, arrastra `n8n/screenshot_workflow.png` a la pestaña.
   - **Pestaña 2 – LangSmith:** smith.langchain.com → tu proyecto → lista de trazas.
     - Si no entras, arrastra `langsmith/screenshot_real_run.png`.
   - **Pestaña 3 – la app** (`localhost:8501`), arriba del todo.
4. **Seguridad:**
   - Cierra en VS Code cualquier pestaña de `.env`.
   - En n8n y LangSmith **no abras** pantallas de credenciales, claves ni ajustes.
   - Cierra el correo y otras pestañas.
5. **Que se lea bien:**
   - Chrome a pantalla completa (**F11**).
   - Zoom al **110 %** en cada pestaña (Ctrl y +).
   - Activa **No molestar** en Windows: campana de notificaciones → No molestar.
6. **Ensaya el recorrido una vez sin grabar.** Son 2 minutos.

## B. Grabar (Recortes de Windows)

1. Pulsa **Win + Shift + R**. Si no hace nada: abre **Recortes**, pulsa el icono de la **cámara de vídeo** y luego **"+ Nuevo"**.
2. Selecciona **toda la pantalla**.
3. **Micrófono y sonido del sistema: APAGADOS.**
4. Pulsa **Iniciar**. Hay una cuenta atrás de 3 s.

### Parte 1 · prueba de concepto (≈ 60 s)
Ve despacio: cuenta "uno-dos" mentalmente entre cada clic.

| Tiempo | Qué haces | Qué dirás encima en la presentación |
|---|---|---|
| 0:00–0:08 | Pestaña n8n, la ejecución con todos los nodos en verde. **Quieto.** | "This is the trigger: a new client inquiry arrives." |
| 0:08–0:25 | Doble clic en el **nodo de la IA**: se ve su salida (tipo de caso y fecha). **Quieto 5 s.** Ciérralo. | "Here the AI classifies it… Look at its answer…" |
| 0:25–0:35 | Doble clic en el **nodo de urgencia** (código). Ciérralo. | "Then code calculates the urgency." |
| 0:35–0:45 | Doble clic en el **nodo final** (borrador de respuesta). Ciérralo. | "And this is the output: a draft reply…" |
| 0:45–1:00 | **Pestaña LangSmith:** se ve la lista de trazas. Clic en una traza: entrada, salida, tokens y tiempo. **Quieto 5 s.** | "LangSmith records every AI call…" |
| 1:00–1:05 | **Pestaña app**, arriba del todo. **Quieto 5 s.** Aquí pausarás el vídeo en la diapositiva 5. | *(pausa)* |

### Parte 2 · MVP (≈ 50 s)

| Tiempo | Qué haces | Qué dirás encima |
|---|---|---|
| 1:05–1:15 | App arriba: "Origen", **5 / 2** y **URGENTE**. Quieto. | "A real Gemini run… It found two hidden errors." |
| 1:15–1:30 | Baja al **primer rojo** (nómina). Abre **"Ver la página 19 con la cita resaltada"**. **Quieto 5 s** en la frase amarilla. | "The payslip says 1,540… Here is the page…" |
| 1:30–1:38 | Baja al **segundo rojo** (convenio). | "And the salary is €700 a year below…" |
| 1:38–1:45 | Baja a **"Aprobación"**: el botón está **gris (bloqueado)**. **Quieto 3 s.** | "And the lawyer cannot approve until the red items are checked." |
| 1:45–1:55 | Sube, marca como revisados los 2 campos rojos, vuelve abajo y escribe **"Abogada de prueba"**. El botón se pone **rojo (activo)**. **Quieto 3 s.** | *(final)* |

5. **Para la grabación:** en la barra de Recortes, botón rojo. **No pulses "Aprobar ficha"**, no hace falta.

## C. Guardar y comprobar (5 min)

1. Recortes guarda el vídeo en **Vídeos → Grabaciones de pantalla**. Cópialo al **Escritorio** con el nombre **`demo_video.mp4`**.
2. Míralo entero una vez. Comprueba que:
   - no aparece ninguna clave, contraseña ni correo;
   - el texto se lee;
   - dura alrededor de 2 minutos.

   Si algo sale mal, repite la grabación: 2 o 3 tomas es normal.
3. **Apunta el segundo exacto en que empieza la parte 2.** Es cuando aparece la app arriba, sobre el minuto 1:05.

## D. Subir a YouTube y enlazar (10 min)

1. YouTube → **Crear → Subir vídeo** → `demo_video.mp4`. Visibilidad: **No listado**.
2. Copia el enlace y ábrelo en una **ventana de incógnito**, para comprobar que se ve sin iniciar sesión.
3. **Mándame el enlace.** Lo pongo en `docs/use_case_definition.md` y en el `README.md`. Después haces el commit y el push.

## E. Si hace falta usarla en la presentación

1. Ten `demo_video.mp4` abierto en el **Reproductor multimedia** de Windows, en pausa en 0:00.
2. Si falla n8n o LangSmith en la diapositiva 5, Alt+Tab al reproductor → **barra espaciadora** → narra → pausa cuando salga la app.
3. Si falla la app en la diapositiva 10, adelanta hasta el inicio de la parte 2 (el segundo que apuntaste) → **barra espaciadora** → narra.
