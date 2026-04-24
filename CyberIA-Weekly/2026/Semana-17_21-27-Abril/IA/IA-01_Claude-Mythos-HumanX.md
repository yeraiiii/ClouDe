---
title: "Claude Mythos Preview: el modelo que Anthropic tuvo que frenar por ser demasiado peligroso"
categoria: inteligencia-artificial
subcategoria: modelo
relevancia: 5
fecha-noticia: 2026-04-09
fuente: "IAeducacion.org / Infobae / Cadena3"
url-fuente: "https://www.iageducacion.org/noticias/noticias-2026/noticias-abril-2026/claude-domina-la-conferencia-humanx-2026"
tags: [anthropic, claude, mythos, HumanX, modelo-frontier, ciberseguridad-IA, 2026, abril]
semana: 17
---

# Claude Mythos Preview: el modelo que Anthropic tuvo que frenar por ser demasiado peligroso

> **TL;DR:** En la conferencia HumanX 2026, Anthropic presentó `Claude Mythos Preview`, un modelo frontier con capacidades de razonamiento y codificación sin precedentes enfocado en ciberseguridad. Su potencial fue tan elevado que la empresa lo limitó a **50 organizaciones** bajo el marco *Proyecto Glasswing*, para evitar que estas capacidades sean explotadas maliciosamente.

[[../Blog-Semana-17|← Volver al blog de la semana]]

---

## ¿Qué ha pasado?

Del **6 al 9 de abril de 2026**, se celebró la segunda edición de la conferencia **HumanX** en el Moscone Center de San Francisco, la cumbre de IA empresarial más importante del año. El gran protagonista fue Anthropic, que desplazó a OpenAI como centro de gravedad del ecosistema y presentó varios anuncios de gran impacto.

El más impactante fue la presentación de **Claude Mythos Preview**, un nuevo modelo frontier con capacidades avanzadas de razonamiento multi-paso y codificación compleja, diseñado específicamente para aplicaciones de **ciberseguridad ofensiva y defensiva**. La potencia del modelo fue tal que Anthropic tomó la decisión de **no publicarlo de forma general** y limitar el acceso a un grupo selecto de 50 organizaciones bajo el **Proyecto Glasswing**.

---

## Contexto técnico

### Claude Mythos Preview — Capacidades declaradas

| Capacidad | Descripción |
|-----------|-------------|
| Razonamiento avanzado | Cadenas de razonamiento de cientos de pasos en problemas de seguridad complejos |
| Análisis de código | Detección autónoma de vulnerabilidades en bases de código grandes |
| CTF solving | Capacidad de resolver desafíos de Capture The Flag nivel experto de forma autónoma |
| Síntesis de exploits | Generación de pruebas de concepto (PoC) para vulnerabilidades conocidas |
| Threat modeling | Modelado automático de superficie de ataque en arquitecturas complejas |

### Proyecto Glasswing — El marco de acceso restringido

Anthropic creó el **Proyecto Glasswing** específicamente para gestionar el acceso a Mythos. Solo las 50 organizaciones seleccionadas pueden usarlo, bajo condiciones estrictas:

- Empresas de ciberseguridad con track record verificado
- Gobiernos y agencias de defensa de países aliados
- Investigadores académicos con protocolos de seguridad establecidos
- Acuerdos de no divulgación y uso responsable

El nombre *Glasswing* (mariposa de alas de cristal, casi invisible) es una referencia a la idea de hacer el software crítico transparente a las vulnerabilidades antes de que los atacantes las vean.

### Otros lanzamientos de Anthropic en HumanX

| Producto | Descripción |
|----------|-------------|
| **Claude Opus 4.7** | Mejora en procesamiento de imágenes (hasta 2.576 px), mayor precisión y seguridad |
| **Claude Design** | Plataforma para crear prototipos, presentaciones y sitios web mediante lenguaje natural |
| **Claude Code** | Ya en $2.500M de revenue anualizado; generó el fenómeno "Claude Mania" |

---

## Métricas de Anthropic en 2026

| Métrica | Valor |
|---------|-------|
| Valoración de Anthropic (feb. 2026) | 380.000 M$ |
| Revenue anualizado total | ~14.000 M$ |
| Revenue anualizado de Claude Code | 2.500 M$ |
| Ronda Series G | Completada en febrero 2026 |
| Posición en AI Index de Stanford | Modelo líder por margen de 2,7 % sobre el siguiente |

---

## ¿Por qué importa?

- **Un modelo de IA que detecta vulnerabilidades automáticamente** cambia radicalmente el equilibrio de poder entre atacantes y defensores. Si los buenos tienen esta herramienta, pueden identificar y parchear fallos antes de que sean explotados. Si cae en manos equivocadas, automatiza el descubrimiento de vulnerabilidades a escala masiva.
- **La restricción de acceso es una señal de madurez:** Anthropic reconoce públicamente que su modelo tiene potencial dual (defensivo y ofensivo) y actúa en consecuencia. Esto es raro en la industria y marca una diferencia filosófica importante con otros labs.
- **La caída de OpenAI como hegemónico:** HumanX 2026 marca un punto de inflexión en la percepción de la industria. Anthropic se posiciona como el laboratorio más serio en cuanto a seguridad y capacidad técnica.
- **Consecuencias para el sector:** Las empresas de ciberseguridad que accedan a Mythos tendrán una ventaja competitiva enorme en auditorías, pentesting y bug bounty.

---

## ¿Qué se puede hacer?

**Para estudiantes y académicos:**
- Seguir las publicaciones del **Proyecto Glasswing** en la web de Anthropic para entender cómo se está usando el modelo.
- Participar en programas de bug bounty para construir el track record necesario para eventuales accesos futuros.
- Estudiar los papers técnicos de Anthropic sobre *Constitutional AI* y *Model Evaluation* para entender cómo evalúan la peligrosidad de un modelo.

**Para la industria:**
- Las organizaciones de ciberseguridad deberían solicitar acceso al Proyecto Glasswing en la web de Anthropic.
- Considerar cómo integrar modelos de IA en flujos de pentesting automatizado (framework PTES + LLM).

---

## Reflexión: IA dual-use en ciberseguridad

Claude Mythos es el ejemplo más claro hasta la fecha del problema del **dual-use** en IA: la misma capacidad que permite detectar una vulnerabilidad de día cero sirve para explotarla. Este dilema no tiene solución técnica perfecta; es fundamentalmente ético y político.

La decisión de Anthropic de limitar el acceso y crear el Proyecto Glasswing es un modelo que otros laboratorios deberían estudiar. Pero plantea también preguntas incómodas: ¿quién decide qué 50 organizaciones tienen acceso? ¿Qué pasa cuando ese control falla?

---

## Relación con el Grado de Ciberseg. e IA

- **Seguridad en IA / AI Safety:** Claude Mythos es el caso de estudio definitivo sobre cómo gestionar modelos de IA con capacidades potencialmente peligrosas. Directamente aplicable a asignaturas de Ética en IA y AI Safety.
- **Hacking Ético y Pentesting:** Las capacidades de Mythos para análisis de código y CTF solving son una versión automatizada de lo que se practica en el grado.
- **Análisis de Vulnerabilidades:** La idea de un modelo que detecta CVEs en código automáticamente es el futuro de la auditoría de seguridad.
- **Política y Regulación de IA:** El Proyecto Glasswing es un mecanismo de gobernanza privada de IA. Compararlo con los marcos regulatorios de la UE (AI Act) es un ejercicio académico muy rico.

> Conecta con: [[CS-01_Patch-Tuesday-Abril-2026|Patch Tuesday Abr 2026]] — Mythos podría, en teoría, haber identificado los zero-days de SharePoint y Defender antes de que los atacantes los explotaran.

---

## Fuentes

- [IAeducacion.org — Claude domina la conferencia HumanX 2026](https://www.iageducacion.org/noticias/noticias-2026/noticias-abril-2026/claude-domina-la-conferencia-humanx-2026)
- [Infobae — La nueva IA de Anthropic detecta vulnerabilidades en todos los SO](https://www.infobae.com/tecno/2026/04/08/la-nueva-ia-de-anthropic-detecta-vulnerabilidades-en-todos-los-sistemas-operativos-del-mundo/)
- [Infobae — Claude Design cambia el diseño y marketing](https://www.infobae.com/tecno/2026/04/23/claude-design-por-que-esta-inteligencia-artificial-de-anthropic-esta-cambiando-el-diseno-y-marketing/)
- [ITSitio — Claude Opus 4.7](https://www.itsitio.com/inteligencia-artificial/claude-opus-4-7-anthropic-mejora-el-procesamiento-de-imagenes-la-precision-y-la-seguridad-en-su-nueva-ia/)
- [Semana — Anthropic pausó una IA por ser considerada arma peligrosa](https://www.semana.com/tecnologia/articulo/podria-paralizarse-todo-en-horas-anthropic-pauso-una-nueva-ia-que-expertos-senalan-como-una-peligrosa-arma/202644/)

---

*Nota publicada el 2026-04-24 · Semana 17 · [[../Blog-Semana-17|Ver resumen semanal]]*
