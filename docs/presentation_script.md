# Speaker script · Capstone Round 2 · Friday 4 December, 12:40

**How to use it:** read the **EN** text out loud, slowly. The **ES** text is only so you understand what you say. Lines in [brackets] are cues, not words. **[→ CLICK: slide N]** marks the exact moment to move to the next slide. Target: **about 9 minutes 40 seconds** (margin below the guide's 10-minute limit), then 2–5 minutes of questions.

## Antes de empezar (12:15) · solo pasas diapositivas
- **Abre `presentation.pptx` con PowerPoint** (carpeta `capstone-jaime`) y pulsa **F5**: empieza a pantalla completa en la diapositiva 1. Si quieres ver tus notas en el portátil mientras el público ve las diapositivas, usa **Alt+F5** (vista del moderador).
- **Para pasar de diapositiva:** flecha **→**, barra espaciadora o clic. **Para volver:** **←**. **Para salir:** **Esc**.
- **Las dos demos son vídeos a pantalla completa en las diapositivas 4 y 10.** Arrancan solos 2 segundos después de que aparezca la diapositiva (comprobado en tu PowerPoint el 4/12 a las 11:25), se reproducen una vez y se quedan quietos en el último fotograma. No tienen sonido: tú hablas encima. **No pulses nada mientras corren;** cuando el vídeo se pare, pulsa **→** para seguir.
- **Mientras corre cada vídeo,** sigue los pasos «CUANDO VEAS… → DI…» de esa diapositiva. El PDF del guion trae una imagen pequeña de cada plano para que lo reconozcas.
- "Do not disturb" activado · `.env` cerrado · si presentas online, comparte **la pantalla entera** (en Zoom, "Pantalla"), no solo la ventana de PowerPoint.
- **Por qué vídeo y no clics en directo:** la guía lo permite (*"Run your POC live or play your recorded demo"*). Así no dependes del wifi, de la IA ni de cambiar de ventana. Todo lo que se ve es real: la parte de la app se capturó en directo esta mañana en tu portátil.
- **Si PowerPoint fallara:** usa `presentation.pdf` (Ctrl+L en Adobe) y, al llegar a las diapositivas 4 y 10, abre `video_poc_slide4.mp4` o `video_mvp_slide10.mp4`.
- **Al Portal se sube `presentation.pdf`** (formato preferido por la guía).

| # | Slide | Time | Length |
|---|---|---|---|
| 1 | Title | 0:00–0:45 | 45 s |
| 2 | The problem | 0:45–1:40 | 55 s |
| 3 | The solution | 1:40–2:20 | 40 s |
| 4 | POC demo (video) | 2:20–3:40 | 1 min 20 s |
| 5 | What the POC shows | 3:40–4:20 | 40 s |
| 6 | Business case | 4:20–5:10 | 50 s |
| 7 | Top 3 risks | 5:10–5:50 | 40 s |
| 8 | Compliance | 5:50–6:55 | 1 min 5 s |
| 9 | Deployment plan | 6:55–8:05 | 1 min 10 s |
| 10 | MVP demo (video) | 8:05–9:10 | 1 min 5 s |
| 11 | Conclusion | 9:10–9:40 | 30 s |

**Checkpoints:** at slide 6 by 4:20 · at slide 9 by 6:55. If you are later, use the cuts at the end.

---

## Slide 1 · Title  ·  0:00–0:45 (45 s)

**EN (read):**

> Good morning. I am Jaime. My client is Chleo, the managing partner of Lexora Laboral, a small employment-law firm in Madrid. Chleo has one fear: that AI is a black box. Since Round 1, the firm and the use case have not changed. But I found cheap legal AI tools already on the market. So I don't sell another tool: I add a verification layer, at eighty-nine euros a month instead of seven hundred and fifty. And I built a working MVP. Today I will show you how her firm can use AI without that fear. [→ CLICK: slide 2]

**ES (understand):** Buenos días. Soy Jaime. Mi cliente es Chleo, socia directora de Lexora Laboral, un pequeño despacho laboralista de Madrid. Chleo tiene un miedo: que la IA sea una caja negra. Desde la ronda 1, el despacho y el caso de uso no han cambiado. Pero encontré herramientas de IA jurídica baratas que ya existen. Así que no vendo otra herramienta: añado una capa de verificación, a 89 € al mes en lugar de 750. Y construí un MVP que funciona. Hoy os enseño cómo su despacho puede usar IA sin ese miedo. [→ CLIC: diapositiva 2]

---

## Slide 2 · The problem  ·  0:45–1:40 (55 s)

**EN (read):**

> Imagine a worker who has just been dismissed. She walks into Chleo's firm with a folder of seventy-five pages: the letter, the contract, twelve payslips. A lawyer needs more than two and a half hours to read it and check that every number matches. Lexora gets about twenty files like this a month. That is fifty-three hours of lawyer time. And there is a clock: twenty business days to challenge the dismissal. Miss it, and the case is lost. Why does this problem persist? Because every figure is checked by hand. And chatbots are no answer: they invent facts, and courts have sanctioned lawyers for that. [→ CLICK: slide 3]

**ES (understand):** Imaginad a una trabajadora a la que acaban de despedir. Entra en el despacho de Chleo con una carpeta de 75 páginas: la carta, el contrato, doce nóminas. Un abogado tarda más de dos horas y media en leerla y comprobar que todas las cifras cuadran. Lexora recibe unos veinte expedientes así al mes: 53 horas de abogado. Y hay un reloj: 20 días hábiles para impugnar el despido; si se pasa, se pierde el caso. ¿Por qué sigue pasando? Porque cada cifra se comprueba a mano. Y los chatbots no son la respuesta: se inventan datos, y los tribunales ya han sancionado a abogados por eso. [→ CLIC: diapositiva 3]

---

## Slide 3 · The solution  ·  1:40–2:20 (40 s)

**EN (read):**

> My solution in one sentence: the AI reads, code checks, and the lawyer approves. It uses a language model to extract data from text, plus normal rules in code. Step one: the case file arrives. Step two: the AI extracts the key facts, and each fact comes with the exact sentence and the page. Step three: code checks the quotes, the figures and the deadline. Step four: the lawyer only reviews what is red, and approves. [→ CLICK: slide 4]

**ES (understand):** Mi solución en una frase: la IA lee, el código comprueba y el abogado aprueba. Usa un modelo de lenguaje para extraer datos del texto, más reglas normales en código. Paso uno: llega el expediente. Paso dos: la IA extrae los datos clave, cada uno con la frase exacta y la página. Paso tres: el código comprueba las citas, las cifras y el plazo. Paso cuatro: el abogado solo revisa lo rojo y aprueba. [→ CLIC: diapositiva 4]

---

## Slide 4 · POC demo (video)  ·  2:20–3:40 (1 min 20 s)

**Vídeo de la prueba de concepto, en 8 partes.** Arranca solo a los 2 segundos. En cada parte: mira la pantalla y, cuando veas lo que describe «En pantalla», lee la frase de «DI». No pulses nada hasta que el vídeo se pare.

### PARTE 1 de 8 · CARTEL INICIAL  (0:00)

- **En pantalla:** Sale un cartel granate que dice “Proof of concept”.

> **DI:** Now the proof of concept. Here it is, running.

*(Ahora la prueba de concepto. Aquí está, funcionando.)*

### PARTE 2 de 8 · FLUJO DE n8n  (0:05)

- **En pantalla:** Aparece el flujo de n8n: cuatro cajas con check verde unidas por flechas.

> **DI:** This is the n8n workflow. The trigger: a new client inquiry arrives. Then the AI step, and then the code.

*(Este es el flujo de n8n. El disparador: llega una consulta nueva. Después el paso de IA y después el código.)*

### PARTE 3 de 8 · PASO DE IA  (0:16)

- **En pantalla:** Zoom a dos cajas: “AI classify (MOCK)” y “Deadline and checklist”.

> **DI:** The AI step classifies it and extracts the date. Here it is a fixed stand-in, to test at no cost.

*(El paso de IA la clasifica y extrae la fecha. Aquí es una respuesta fija, para probar sin coste.)*

### PARTE 4 de 8 · SALIDA (TABLA)  (0:25)

- **En pantalla:** Una tabla: documentos que pedir y un borrador de respuesta en español.

> **DI:** And this is the output: the documents to ask the client for, and a draft reply that a lawyer approves before it is sent. So no dismissal waits unseen while the twenty-day clock runs.

*(Y esta es la salida: los documentos que pedir y un borrador que un abogado aprueba antes de enviarlo. Así ningún despido se queda sin ver mientras corre el plazo de 20 días.)*

### PARTE 5 de 8 · CÓDIGO  (0:40)

- **En pantalla:** Un trozo de código (letras de colores sobre fondo claro).

> **DI:** The deadline and the urgency are rules in code, not AI. Chleo can read them.

*(El plazo y la urgencia son reglas en código, no IA. Chleo puede leerlas.)*

### PARTE 6 de 8 · LANGSMITH: PANEL  (0:48)

- **En pantalla:** El panel de LangSmith con tres gráficas (líneas verde y roja).

> **DI:** LangSmith records every AI call: input, output, time and cost. Failures are recorded too.

*(LangSmith registra cada llamada a la IA: entrada, salida, tiempo y coste. También los fallos.)*

### PARTE 7 de 8 · LANGSMITH: UNA TRAZA  (0:58)

- **En pantalla:** Una lista: fields, flags, salary_mismatch, n_green 4, n_red 1.

> **DI:** Inside one trace: four facts in green, one in red, the salary mismatch.

*(Dentro de una traza: cuatro datos en verde y uno en rojo, el salario que no cuadra.)*

### PARTE 8 de 8 · EJECUCIÓN REAL (TERMINAL)  (1:07)

- **En pantalla:** Una pantalla negra (terminal) con puntos verdes y rojos.

> **DI:** And this is the real Gemini run: every fact with its page, and the mismatches in red. The real model works.

*(Y esta es la ejecución real con Gemini: cada dato con su página y lo que no cuadra en rojo. El modelo real funciona.)*

### FIN DEL VÍDEO

El vídeo se queda quieto. Pausa de un segundo y **[→ CLICK: slide 5]**.

---

## Slide 5 · What the POC shows  ·  3:40–4:20 (40 s)

**EN (read):**

> I chose n8n because it is visual and easy for a small firm, and LangSmith for monitoring. The workflow is four boxes Chleo can read: that answers her black-box fear. What it proves: the three pieces work together, and every AI step leaves a trace. What it doesn't prove yet: how accurate it is with real client files. We measure that in the pilot. For production, I would add real email intake, servers in Europe and a paid AI plan. [→ CLICK: slide 6]

**ES (understand):** Elegí n8n porque es visual y fácil para un despacho pequeño, y LangSmith para la monitorización. El flujo son cuatro cajas que Chleo puede leer: eso responde a su miedo a la caja negra. Qué demuestra: que las tres piezas funcionan juntas y que cada paso de la IA deja rastro. Qué no demuestra todavía: lo precisa que es con expedientes reales; eso lo medimos en el piloto. Para producción añadiría recepción real de correo, servidores en Europa y un plan de IA de pago. [→ CLIC: diapositiva 6]

---

## Slide 6 · Business case  ·  4:20–5:10 (50 s)

**EN (read):**

> Building it takes me ninety to one hundred and eighty hours. Running it costs the firm ninety-four euros a month, plus about thirty hours of its own time to learn it. The value: almost two hours saved per file, twenty-one files a month. I count only half as money: a free hour is money only if you bill it. In the central case, that is about one thousand seven hundred euros a month. The firm breaks even in month four, with a return of three hundred and sixty-eight percent in year one. These are estimates: the pilot will validate them. [→ CLICK: slide 7]

**ES (understand):** Construirlo me lleva de 90 a 180 horas. Al despacho le cuesta 94 € al mes, más unas 30 horas de su tiempo para aprender a usarlo. El valor: casi dos horas ahorradas por expediente, 21 expedientes al mes. Solo cuento la mitad como dinero: una hora libre solo es dinero si se factura. En el escenario central son unos 1.700 € al mes. El despacho recupera la inversión en el mes 4, con un retorno del 368 % el primer año. Son estimaciones: el piloto las validará. [→ CLIC: diapositiva 7]

---

## Slide 7 · Top 3 risks  ·  5:10–5:50 (40 s)

**EN (read):**

> I scored twenty-six risks. These three could derail the project. First, the lawyer trusts the green items blindly: high likelihood, high impact. So the app blocks approval until every red item is checked. Second, a wrong deadline, because today it only knows national holidays. The app warns the lawyer, and the next version uses the court calendar. Third, client data leaving the EU. In production: a paid AI plan, a data agreement and EU servers. These risks are manageable, and this is how. [→ CLICK: slide 8]

**ES (understand):** Puntué 26 riesgos. Estos tres podrían hacer fracasar el proyecto. Primero, que el abogado se fíe a ciegas de los verdes: probabilidad alta, impacto alto. Por eso la app bloquea la aprobación hasta revisar todos los rojos. Segundo, un plazo mal calculado, porque hoy solo conoce los festivos nacionales. La app avisa al abogado, y la siguiente versión usa el calendario del juzgado. Tercero, que los datos de clientes salgan de la UE. En producción: plan de IA de pago, contrato de datos y servidores en la UE. Son riesgos manejables, y así se gestionan. [→ CLIC: diapositiva 8]

---

## Slide 8 · Compliance  ·  5:50–6:55 (1 min 5 s)

**EN (read):**

> Under the EU AI Act, the system is not high-risk. The justice category is for AI used by courts, not by a private law firm. The employment category is for employers deciding about their own staff, and here the workers are our clients. Also, the system only prepares the work: a lawyer always decides. Two obligations apply: AI training for the staff and, if a chatbot ever answers people on its own, telling them it is an AI. Under GDPR, the system handles client data, sometimes health data. The legal basis is defending a legal claim. A data protection impact assessment is needed, because the data is sensitive. Before real files: data agreements and a paid AI plan. So this system can be deployed compliantly, because a lawyer always decides. [→ CLICK: slide 9]

**ES (understand):** Según el Reglamento europeo de IA, el sistema no es de alto riesgo. La categoría de justicia es para la IA que usan los tribunales, no un despacho privado. La de empleo es para empresas que deciden sobre su propio personal, y aquí los trabajadores son nuestros clientes. Además, el sistema solo prepara el trabajo: siempre decide un abogado. Se aplican dos obligaciones: formar al personal en IA y, si un chatbot llegara a contestar solo, avisar de que es una IA. En protección de datos, el sistema maneja datos de clientes, a veces de salud. La base legal es la defensa de una reclamación. Hace falta una evaluación de impacto, porque los datos son sensibles. Antes de usar expedientes reales: contratos de datos y un plan de IA de pago. Así que se puede desplegar cumpliendo la ley, porque siempre decide un abogado. [→ CLIC: diapositiva 9]

---

## Slide 9 · Deployment plan  ·  6:55–8:05 (1 min 10 s)

**EN (read):**

> The proof of concept is done. Next, a sixty-day pilot with one lawyer: two weeks to prepare, then three weeks in shadow mode: the lawyer works as usual, and the system runs in parallel, so nothing depends on the AI. Then three weeks working with it. Full deployment needs three numbers: ninety percent of fields correct, no invented data accepted, and less than one hour per file. Who buys this? Employment-law firms with more than fifteen cases a month. I sell it in person, firm by firm, as a hosted service with a real person behind it: eighty-nine euros a month, and the first file is free. Then it grows step by step: scanned PDFs and local holidays, then email intake and a verified timeline, then wage claims. The price follows: eighty-nine, then ninety-nine euros. [→ CLICK: slide 10]

**ES (understand):** La prueba de concepto está hecha. Después, un piloto de 60 días con un abogado: dos semanas de preparación y luego tres semanas en modo sombra: el abogado trabaja como siempre y el sistema funciona en paralelo, así que nada depende de la IA. Luego, tres semanas trabajando con él. Para pasar a todo el despacho hacen falta tres cifras: 90 % de campos correctos, ningún dato inventado aceptado y menos de una hora por expediente. ¿Quién lo compra? Despachos laboralistas con más de 15 casos al mes. Lo vendo en persona, despacho a despacho, como servicio alojado con una persona real detrás: 89 € al mes y el primer expediente gratis. Después crece paso a paso: PDF escaneados y festivos locales, luego recepción por correo y cronología verificada, luego reclamaciones salariales. El precio acompaña: 89 y después 99 €. [→ CLIC: diapositiva 10]

---

## Slide 10 · MVP demo (video)  ·  8:05–9:10 (1 min 5 s)

**Vídeo de la MVP, en 10 partes.** Arranca solo a los 2 segundos. En cada parte: mira la pantalla y, cuando veas lo que describe «En pantalla», lee la frase de «DI». No pulses nada hasta que el vídeo se pare.

### PARTE 1 de 10 · CARTEL “THE MVP”  (0:00)

- **En pantalla:** Sale un cartel granate que dice “The MVP”.

> **DI:** The proof of concept showed it was possible. Here is the beginning of the real product.

*(La prueba de concepto demostró que era posible. Aquí está el principio del producto real.)*

### PARTE 2 de 10 · APP: RESUMEN  (0:06)

- **En pantalla:** La app, arriba: “Verificados 5 · A revisar 2” y un aviso rojo URGENTE.

> **DI:** A real Gemini run, twenty-eight pages: five facts verified, two to review.

*(Ejecución real con Gemini, 28 páginas: cinco datos verificados, dos a revisar.)*

### PARTE 3 de 10 · PRIMER ROJO (NÓMINA)  (0:13)

- **En pantalla:** Baja hasta el primer punto rojo: “Salario base mensual… 1.540 €”.

> **DI:** The deadline is urgent: three days. The first red: the payslip says 1,540 euros, the contract 1,600.

*(El plazo es urgente: tres días. Primer rojo: la nómina dice 1.540 €, el contrato 1.600.)*

### PARTE 4 de 10 · PÁGINA 19  (0:22)

- **En pantalla:** Se abre la nómina con una frase en amarillo.

> **DI:** Here is page nineteen, with the exact sentence highlighted.

*(Aquí está la página 19, con la frase exacta resaltada.)*

### PARTE 5 de 10 · SEGUNDO ROJO (CONVENIO)  (0:30)

- **En pantalla:** El segundo punto rojo: “Mínimo anual del convenio… 23.100 €”.

> **DI:** Second red: the salary is seven hundred euros a year below the agreement.

*(Segundo rojo: el salario está 700 € al año por debajo del convenio.)*

### PARTE 6 de 10 · APROBACIÓN BLOQUEADA  (0:36)

- **En pantalla:** “Aprobación” con el botón gris.

> **DI:** And the approval is locked: the reds are not reviewed yet.

*(Y la aprobación está bloqueada: los rojos aún no se han revisado.)*

### PARTE 7 de 10 · REVISIÓN DE LOS ROJOS  (0:41)

- **En pantalla:** La casilla “Revisado por el abogado” se marca.

> **DI:** The lawyer checks each red item and marks it as reviewed.

*(El abogado comprueba cada rojo y lo marca como revisado.)*

### PARTE 8 de 10 · FALTA EL NOMBRE  (0:49)

- **En pantalla:** Otra vez “Aprobación”: el nombre está vacío.

> **DI:** Only the name is missing.

*(Solo falta el nombre.)*

### PARTE 9 de 10 · APROBACIÓN ACTIVA  (0:52)

- **En pantalla:** Aparece “Abogada de prueba” y el botón rojo activo.

> **DI:** With the name, approval is enabled, and the file records who approved it.

*(Con el nombre se activa la aprobación, y la ficha registra quién la aprobó.)*

### PARTE 10 de 10 · CARTEL FINAL  (0:58)

- **En pantalla:** Cartel final: “The AI reads, code checks, the lawyer approves.”

> **DI:** The AI reads, code checks, the lawyer approves.

*(La IA lee, el código comprueba y el abogado aprueba.)*

### FIN DEL VÍDEO

El vídeo se queda quieto. Pausa de un segundo y **[→ CLICK: slide 11]**.

---

## Slide 11 · Conclusion  ·  9:10–9:40 (30 s)

**EN (read):**

> Each file goes from more than two and a half hours to about forty-five minutes, and every fact points to its page. On compliance, it is not high-risk, because a lawyer always makes the decision. So my proposal is simple: a sixty-day shadow pilot with one lawyer and twenty to thirty real anonymised files, to validate these assumptions. Thank you. Any questions? [Stay on this slide for the questions.]

**ES (understand):** Cada expediente pasa de más de dos horas y media a unos 45 minutos, y cada dato señala su página. En cumplimiento, no es de alto riesgo, porque la decisión siempre la toma un abogado. Así que mi propuesta es sencilla: un piloto en sombra de 60 días con un abogado y 20–30 expedientes reales anonimizados, para validar estas hipótesis. Gracias. ¿Preguntas? [Quédate en esta diapositiva para las preguntas.]

---

## If you are still running late
Only if needed, cut: (1) "The price follows: eighty-nine, then ninety-nine euros." on slide 9 (–4 s); (2) "Chleo has one fear: that AI is a black box." on slide 1 (–4 s). The two videos have a fixed length. Never cut what changed since Round 1 (slide 1), the tools and why (slide 5), the classification reason (slide 8) or the pilot ask (slide 11): the guide asks for them.

## Guide checklist (pf-05)
The guide's minimum times add up to 10 min 30 s, more than the 10-minute limit, so the 10-minute limit comes first: slides 3, 6, 7 and 9 run a little under their guide minimum, and the demos and the problem get their full time.

| Guide requirement | Where |
|---|---|
| Bridge from Round 1, one slide or 30 s | Said on slide 1 (about 25 s) |
| Title: project, use case, name (30 s) | Slide 1 |
| Problem: story, who, cost, why it persists (1–2 min) | Slide 2 · 55 s |
| Solution: one sentence, AI type, how, workflow diagram (1–2 min) | Slide 3 · 40 s |
| POC demo narrated (trigger, AI, output), then tools and why, proves / doesn't prove, production (2–3 min) | Slides 4–5 · 2 min |
| ROI: build and run cost, value, ROI 12 and 36 months, break-even, one table, uncertainty (1–2 min) | Slide 6 · 50 s |
| Top 2–3 risks with likelihood/impact and mitigation; "manageable, here is how" (1 min) | Slide 7 · 40 s |
| AI Act class and why, obligations; GDPR data, legal basis, DPIA; key message; gaps (1–2 min) | Slide 8 · 1 min 5 s |
| POC → Pilot → Full with timeline; who buys, how, price; greenlight metrics; model (1–2 min) | Slide 9 · 1 min 10 s (includes how the project grows) |
| MVP demo: "what the POC showed was possible… the beginning of the real product" (1–2 min) + backup recording | Slide 10 · 1 min 5 s · backup: demo_video.mp4 |
| Conclusion: value, compliance, 60-day pilot to validate assumptions (30 s) | Slide 11 |
| 10–12 slides excluding title and backup | 10 + title; 6 annex slides |
| Body text ≥ 24 pt, clean palette, diagrams, one idea per slide | Checked on every slide |
| Q&A: the 6 example questions + main weaknesses | Table below |
| Submit presentation.pdf in the project folder before the slot | presentation.pdf in the repo root |

## Questions they may ask (short answers)
| Question | Short answer (EN) | En español |
|---|---|---|
| How will the project grow? | Step by step, only what deepens the case file: scanned PDFs and local holidays first; then email-forward intake and a verified timeline (€99 for new clients); then wage claims and severance. Not inbox reading, contract review or case law: others already do that. (Annex A and B.) | Paso a paso, solo lo que mejora el expediente: primero PDF escaneados y festivos locales; luego recepción por correo y cronología verificada (99 € para clientes nuevos); luego reclamaciones salariales e indemnizaciones. No leer toda la bandeja, ni revisar contratos ni jurisprudencia: eso ya lo hacen otros. (Anexos A y B.) |
| Why not just use an existing tool (LAIER, Maite) instead of building this? | They are broad and cheap, and the firm can keep using them. None of them checks every fact against its page with code, cross-checks payslip and contract, or blocks approval until the reds are reviewed. I add that verification layer on top, with a person you can call. | Son amplias y baratas, y el despacho puede seguir usándolas. Ninguna comprueba con código cada dato contra su página, cruza nómina y contrato o bloquea la aprobación hasta revisar los rojos. Yo añado esa capa de verificación encima, con una persona a la que llamar. |
| Was the AI in the n8n demo real? | Not in that run: the AI step returned a fixed answer in the same format, because my API key failed that day. The real Gemini call is shown at the end of the POC video and in the MVP. | En esa ejecución no: el paso de IA devolvía una respuesta fija con el mismo formato, porque mi clave falló ese día. La llamada real a Gemini se ve al final del vídeo de la prueba de concepto y en el MVP. |
| Why a video and not a live demo? | The guide allows a recorded demo. It removes the Wi-Fi and AI-service risk, and everything shown is real: the MVP part was captured live from the app this morning. | La guía permite una demo grabada. Así no dependo del wifi ni del servicio de IA, y todo lo que se ve es real: la parte del MVP se capturó en directo esta mañana. |
| How did you get the hours saved? | From the research file: 65–85 pages at about 40 pages an hour, plus cross-checks, gives 2.6 hours per file today. With the system, about 45 minutes, so 1.85 hours saved. Only half counts as money. The pilot measures it. | Del archivo de investigación: 65–85 páginas a unas 40 por hora, más comprobaciones, salen 2,6 horas por expediente hoy. Con el sistema, unos 45 minutos: 1,85 horas ahorradas. Solo cuento la mitad como dinero. El piloto lo mide. |
| How did you classify the system under the AI Act? | Not prohibited. Not high-risk: Annex III point 8 covers AI used by courts, point 4 covers employers deciding about their staff; here a private firm defends workers. And it only prepares work for a lawyer (art. 6.3). | No está prohibido. No es de alto riesgo: el punto 8 del Anexo III cubre la IA de los tribunales y el punto 4 la de empresas sobre su personal; aquí un despacho privado defiende a trabajadores. Y solo prepara trabajo para un abogado (art. 6.3). |
| What happens if the AI output is wrong? Who is liable? | The lawyer approves every file and remains responsible, as the Bar Council requires. The system makes errors visible: red items, quotes and pages. | El abogado aprueba cada ficha y sigue siendo responsable, como exige la Abogacía. El sistema hace visibles los errores: rojos, citas y páginas. |
| A client asks to delete their data. | The firm deletes the file and its AI cache and traces; deletion is included in the data agreements. | El despacho borra el expediente, su caché y sus trazas; el borrado está en los contratos de datos. |
| What would you do differently with more time? | Test on 20–30 real anonymised files and talk to 5–10 firms before building more. | Probar con 20–30 expedientes reales anonimizados y hablar con 5–10 despachos antes de construir más. |
| Main weaknesses of the project? | It does one thing, it has only been tested on fictitious files, and it depends on me. The pilot and the growth plan address each one. | Hace una sola cosa, solo se ha probado con expedientes ficticios y depende de mí. El piloto y el plan de crecimiento responden a cada una. |
| Why would a firm hire you if tools cost €20? | I don’t replace those tools. I implement them with a review procedure and add the checks they don’t do. | No sustituyo esas herramientas: las implanto con un procedimiento de revisión y añado las comprobaciones que no hacen. |
| Your system has no legal database? | That is a scope decision. Others already have the law; I connect to them and keep the data they don’t, like salary tables. | Es una decisión de alcance: otros ya tienen la ley; me conecto a ellos y cuido los datos que no tienen. |
| What does the Stanford study measure, and what not? | Legal research tools in the US. Not data extraction from a client’s file. | Herramientas de investigación jurídica en EE. UU., no extracción de datos de un expediente. |
| Why not just ChatGPT and a lawyer checks? | Because the check is done by code on every fact, with the page, and the approval is recorded. A person alone gets tired and trusts. | Porque la comprobación la hace el código en cada dato, con su página, y la aprobación queda registrada; una persona sola se cansa y se fía. |
| A quote exists, but the AI understood it wrong? | That is a real limit. The lawyer can mark a green as doubtful; next step is running the AI twice and comparing. | Es un límite real: el abogado puede marcar un verde como dudoso; el siguiente paso es ejecutar la IA dos veces y comparar. |
| Is a freed hour money? | Only if it is billed or used for more cases. That is why I count 50 %, and the pilot measures it. | Solo si se factura o se usa para más casos; por eso cuento el 50 % y el piloto lo mide. |
| Why don’t you save simulated results? | So nobody ever confuses a simulation with a real AI result. | Para que nadie confunda nunca una simulación con un resultado real de la IA. |
| Where is the real cost? | Not the AI (about 25 cents a file). For the firm, its own time learning to use it; for me, building it and supporting each firm. | No en la IA (unos 25 céntimos por expediente). Para el despacho, su propio tiempo aprendiendo a usarlo; para mí, construirlo y atender a cada despacho. |
| What is included in the €89? | Up to 20 files a month, maintenance, and me: WhatsApp or phone, your agreement loaded, a monthly review, up to 1.5 hours a month. | Hasta 20 expedientes al mes, el mantenimiento y yo: WhatsApp o teléfono, tu convenio cargado y una revisión mensual, hasta 1,5 horas al mes. |
| For €20 per user LAIER does much more. | True. I don't compete on breadth. I check every fact and I am a person you can call. You can use both: per person I cost less than one LAIER user. | Es verdad. No compito en amplitud: compruebo cada dato y soy una persona a la que puedes llamar. Puedes usar los dos: por persona cuesto menos que un usuario de LAIER. |
| Can you live from this? | Not in year one: building it takes about 90–180 hours, so it pays little per hour. From year two, with about 15–20 firms, yes. I combine it with workshops and implementing other tools. | El primer año no: construirlo lleva unas 90–180 horas y sale a poco por hora. Desde el segundo año, con unos 15–20 despachos, sí. Lo combino con talleres e implantación de otras herramientas. |
| Why don't you read the email like LAIER? | Reading a firm's whole inbox needs a security review by Google or Microsoft and means holding all its mail. Forwarding gives most of the value with much less risk. | Leer todo el correo de un despacho exige una revisión de seguridad de Google o Microsoft y supone custodiar todo su correo. Reenviar da casi todo el valor con mucho menos riesgo. |
| Why such a low price? | It is an entry strategy for a crowded market, with a roadmap: €89 at launch, €99 for new clients when email forwarding and the timeline arrive, about €109 after a year. Early clients keep €89 and get the improvements free. | Es una estrategia de entrada en un mercado saturado, con hoja de ruta: 89 € al lanzar, 99 € para clientes nuevos cuando lleguen el reenvío de correo y la cronología, unos 109 € al año. Los primeros clientes mantienen 89 € y reciben las mejoras gratis. |
