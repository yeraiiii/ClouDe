---
title: "Glosario técnico — CyberIA Weekly"
tipo: recurso
tags: [glosario, terminología, ciberseguridad, IA, definiciones]
updated: 2026-04-24
---

# Glosario técnico

> Definiciones de los términos técnicos más usados en las noticias de Ciberseguridad e Inteligencia Artificial. Se actualiza con cada nueva edición semanal.

[[../Inicio|← Volver al Inicio]]

---

## Ciberseguridad

### A

**APT (Advanced Persistent Threat)**
Grupo de atacantes (generalmente patrocinados por estados) que mantiene acceso prolongado y sigiloso a redes objetivo. Ejemplos: Lazarus Group (Corea del Norte), Fancy Bear (Rusia).

**Adversarial ML / Adversarial Attack**
Técnica que introduce perturbaciones mínimas (imperceptibles para humanos) en datos de entrada para engañar a modelos de ML. Usado para evadir detectores de deepfake o sistemas de reconocimiento facial.

### B

**BlueHammer**
Nombre del exploit público para la vulnerabilidad CVE-2026-33825 de Microsoft Defender. Permite escalar privilegios hasta nivel SYSTEM.

**Bug Bounty**
Programa de recompensas económicas ofrecido por empresas a investigadores que descubren y reportan vulnerabilidades de forma responsable.

### C

**CVE (Common Vulnerabilities and Exposures)**
Sistema de identificación único para vulnerabilidades de software. Formato: CVE-AÑO-NÚMERO. Gestionado por MITRE.

**CVSS (Common Vulnerability Scoring System)**
Escala estándar (0–10) que mide la severidad de una vulnerabilidad. Crítica: 9-10, Alta: 7-8.9, Media: 4-6.9, Baja: 0-3.9.

**CTF (Capture The Flag)**
Competición de ciberseguridad donde los participantes resuelven retos técnicos (criptografía, explotación, forense digital, web hacking) para obtener una "bandera" (flag).

**CPS (Cyber-Physical System)**
Sistema donde componentes computacionales controlan procesos físicos del mundo real (fábricas, robots, vehículos, infraestructura crítica).

### D

**Deepfake**
Contenido audiovisual generado o manipulado por IA (generalmente redes GAN o modelos de difusión) para hacer que una persona parezca decir o hacer algo que no hizo.

**DFaaS (Deepfake-as-a-Service)**
Modelo de negocio criminal donde se venden kits de deepfake en tiempo real como servicio, incluyendo intercambio de cara, clonación de voz y bypass de sistemas KYC.

**DoS / DDoS (Denial of Service / Distributed DoS)**
Ataque que busca inhabilitar un servicio inundándolo de peticiones hasta que no pueda atender a usuarios legítimos.

**Dual-use**
Tecnología que puede usarse tanto para fines legítimos (defensa, investigación) como maliciosos (ataque, espionaje). El problema central de la IA aplicada a ciberseguridad.

### E

**EoP (Elevation of Privilege)**
Tipo de vulnerabilidad que permite a un atacante con acceso limitado obtener privilegios superiores (ej: de usuario normal a SYSTEM/root).

**Exploit**
Código o técnica que aprovecha una vulnerabilidad para ejecutar acciones no autorizadas en un sistema.

### F

**Face Swap (intercambio de caras)**
Técnica de IA que sustituye el rostro de una persona en un vídeo o imagen en tiempo real por el de otra, preservando la expresión y movimientos originales.

**Firmware**
Software de bajo nivel que controla directamente el hardware de un dispositivo. Difícil de actualizar y vulnerable si no se parchan correctamente.

### G

**GAN (Generative Adversarial Network)**
Arquitectura de deep learning compuesta por dos redes en competencia: una generadora (crea contenido falso) y una discriminadora (intenta detectarlo). Base de muchos deepfakes.

### H

**HackTheBox / TryHackMe**
Plataformas de práctica de ciberseguridad con máquinas virtuales vulnerables, CTFs y retos guiados.

### I

**IOC (Indicator of Compromise)**
Evidencia forense de que un sistema ha sido comprometido: hashes de ficheros maliciosos, IPs de servidores C2, dominios, etc.

**IDS / IPS (Intrusion Detection/Prevention System)**
Sistemas que monitorizan el tráfico de red para detectar (IDS) o bloquear (IPS) actividad maliciosa.

### K

**KYC (Know Your Customer)**
Proceso regulatorio que obliga a entidades financieras a verificar la identidad de sus clientes. Objetivo principal de los kits DFaaS.

### L

**Liveness Detection**
Sistema de verificación de identidad que confirma que el sujeto es una persona real presente en tiempo real (no una foto o vídeo). Los kits deepfake modernos buscan eludirlo.

**Lazarus Group**
Grupo APT vinculado a Corea del Norte, responsable de múltiples ciberataques a instituciones financieras, exchanges de criptomonedas y gobiernos occidentales.

### M

**Malvertising**
Distribución de malware a través de anuncios publicitarios aparentemente legítimos en webs de confianza.

**MITRE ATT&CK**
Base de conocimiento y framework que documenta las tácticas, técnicas y procedimientos (TTPs) usadas por grupos de atacantes reales. Referencia estándar en la industria.

### O

**OSINT (Open Source Intelligence)**
Recopilación de información de fuentes abiertas y públicas (redes sociales, registros DNS, shodan, etc.) para obtener inteligencia sobre objetivos.

**OWASP Top 10**
Lista de las 10 vulnerabilidades web más críticas según el Open Web Application Security Project. Referencia estándar para auditorías de seguridad web.

### P

**Patch Tuesday**
Término para el martes de cada mes en que Microsoft publica sus actualizaciones de seguridad (segundo martes de cada mes).

**Phishing**
Ataque de ingeniería social mediante emails, SMS o webs falsas que imitan a entidades legítimas para robar credenciales o datos.

**PoC (Proof of Concept)**
Código de demostración mínimo que prueba que una vulnerabilidad es explotable. No está optimizado para uso real en ataques.

**Privilege Escalation (EoP)**
Ver: *EoP*.

### R

**RaaS (Ransomware-as-a-Service)**
Modelo de negocio criminal donde los autores de ransomware lo alquilan a otros delincuentes a cambio de un porcentaje del rescate.

**RBI (Remote Browser Isolation)**
Tecnología que ejecuta el navegador en un servidor remoto y solo envía al usuario una representación visual segura, protegiendo el endpoint de exploits de navegador.

**RCE (Remote Code Execution)**
Vulnerabilidad que permite a un atacante ejecutar código arbitrario en el sistema víctima de forma remota, sin acceso físico y generalmente sin autenticación.

### S

**SIEM (Security Information and Event Management)**
Plataforma que agrega, correlaciona y analiza logs de seguridad de múltiples fuentes para detectar incidentes. Ejemplos: Splunk, Microsoft Sentinel, Elastic SIEM.

**Spoofing**
Técnica de suplantación de identidad: de email (From: falsificado), IP, DNS, o identidad visual.

**SWG (Secure Web Gateway)**
Proxy de seguridad que inspecciona el tráfico web antes de que llegue al usuario, bloqueando accesos a URLs maliciosas y contenido peligroso.

### T

**Threat Intelligence (CTI)**
Proceso de recopilación, análisis y difusión de información sobre amenazas cibernéticas actuales y emergentes para mejorar la defensa.

**TTP (Tactics, Techniques and Procedures)**
Las tres dimensiones del comportamiento de los atacantes, según el framework MITRE ATT&CK.

### U

**Use-After-Free**
Tipo de vulnerabilidad de memoria donde un programa accede a memoria que ya ha sido liberada, permitiendo al atacante controlar el contenido de esa memoria.

### V

**VoiceClone / Voice Conversion**
Tecnología de IA que replica la voz de una persona a partir de una muestra de audio corta. Usada en ataques de suplantación telefónica y deepfakes de audio.

### Z

**Zero-Day (0-day)**
Vulnerabilidad desconocida para el fabricante del software, y por tanto sin parche disponible. Los atacantes la explotan antes de que exista corrección.

---

## Inteligencia Artificial

### A

**Agentic AI / Agente IA**
Sistema de IA que puede planificar y ejecutar acciones de forma autónoma para completar objetivos complejos, sin intervención humana en cada paso.

**AI Act (Reglamento Europeo de IA)**
Primera ley europea regulatoria de la inteligencia artificial, en vigor desde 2024. Clasifica los sistemas de IA por riesgo y establece obligaciones proporcionales.

**AI Safety**
Campo de investigación que estudia cómo garantizar que los sistemas de IA son seguros, alineados con los valores humanos y bajo control humano efectivo.

**Alignment**
El problema de asegurar que los objetivos y comportamientos de un sistema de IA están alineados con los valores e intenciones de sus usuarios y de la sociedad.

### B

**Benchmark**
Prueba o conjunto de pruebas estándar para medir el rendimiento de modelos de IA. Ejemplos: MMLU (conocimiento general), HumanEval (codificación), MATH (razonamiento matemático).

### C

**Constitutional AI**
Enfoque de Anthropic para alinear modelos de IA mediante un conjunto de principios explícitos (la "constitución") que guían su comportamiento.

### D

**Diffusion Model**
Tipo de modelo generativo que aprende a crear datos (imágenes, audio) mediante un proceso de añadir y luego eliminar ruido de forma controlada. Base de Stable Diffusion, DALL-E, etc.

**Dual-use (IA)**
Ver definición en Ciberseguridad. En IA: modelos capaces tanto de detectar vulnerabilidades como de explotarlas.

### E

**Embodied AI / IA Física**
IA que opera en el mundo físico a través de un cuerpo robótico, capaz de percibir su entorno con sensores y actuar sobre él físicamente.

**Emergent Capability**
Habilidad que aparece en un modelo de IA a partir de cierto umbral de tamaño o entrenamiento, sin haber sido explícitamente enseñada.

### F

**Fine-tuning**
Proceso de adaptar un modelo de IA preentrenado a una tarea específica mediante entrenamiento adicional con datos especializados.

**Foundation Model**
Modelo de IA de gran escala entrenado sobre cantidades masivas de datos, que sirve como base para múltiples aplicaciones posteriores (GPT-4, Claude, Gemini).

**Frontier Model**
El modelo de IA más capaz disponible en un momento dado, generalmente en la frontera del estado del arte. Requiere evaluaciones especiales de seguridad.

### G

**GAN (Generative Adversarial Network)**
Ver en sección Ciberseguridad. También base de muchas capacidades de IA generativa.

**Glasswing (Proyecto)**
Marco de acceso restringido creado por Anthropic para gestionar el uso de Claude Mythos Preview. Solo 50 organizaciones verificadas tienen acceso.

### H

**Hallucination**
Fenómeno por el cual un modelo de IA genera información plausible pero incorrecta o inventada, presentándola con aparente confianza.

### L

**LLM (Large Language Model)**
Modelo de lenguaje de gran escala entrenado sobre texto masivo para generar, resumir, traducir y razonar con texto. Ejemplos: GPT-4, Claude, Gemini.

**Liveness Detection**
Ver en sección Ciberseguridad. En IA: también se usa para verificar que un usuario interactuando con un sistema es humano y está presente en tiempo real.

### M

**Multimodal**
Modelo de IA capaz de procesar y generar múltiples tipos de datos simultáneamente: texto, imagen, audio, vídeo.

**Model Collapse**
Fenómeno teórico donde los modelos de IA futuros se degradan al ser entrenados sobre datos generados por IA anterior, perdiendo diversidad y calidad.

### P

**Prompt Injection**
Ataque donde se introducen instrucciones maliciosas en el input de un LLM para hacer que ignore su sistema prompt y ejecute acciones no autorizadas.

**RLHF (Reinforcement Learning from Human Feedback)**
Técnica de entrenamiento donde humanos evalúan las respuestas de un modelo y esa retroalimentación se usa para ajustarlo hacia comportamientos deseables.

### R

**RAG (Retrieval-Augmented Generation)**
Técnica que combina la generación de LLMs con la recuperación de información de bases de datos externas, reduciendo alucinaciones y permitiendo conocimiento actualizado.

**Reasoning Model**
Modelo de IA que genera cadenas de razonamiento intermedias antes de dar una respuesta, mejorando significativamente en tareas complejas. Ejemplos: Claude 3.7 Sonnet, o1 de OpenAI.

**ROS (Robot Operating System)**
Framework estándar de código abierto para programar sistemas robóticos. Usado en Atlas y la mayoría de robots modernos. No fue diseñado con seguridad como prioridad.

### S

**Stable Diffusion**
Modelo de difusión de código abierto para generación de imágenes. Frecuentemente usado como base para herramientas de deepfake y generación de documentos falsos.

### T

**Token**
Unidad mínima de texto que procesa un LLM. Aproximadamente 1 token ≈ 0,75 palabras en inglés.

**Transformer**
Arquitectura de red neuronal, base de prácticamente todos los LLMs modernos. Introducida por Google en el paper "Attention is All You Need" (2017).

**TTS (Text-to-Speech)**
Síntesis de voz a partir de texto. Los modelos de TTS neural modernos son la base de los sistemas de clonación de voz usados en ataques de deepfake de audio.

### V

**Vision-Language Model (VLM)**
Modelo multimodal capaz de procesar y razonar sobre imágenes y texto simultáneamente. Claude Opus 4.7 incluye capacidades VLM mejoradas.

---

*Última actualización: 2026-04-24 · [[../Inicio|Volver al Inicio]]*
