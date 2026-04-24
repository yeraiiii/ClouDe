---
title: "Patch Tuesday Abril 2026: 167 vulnerabilidades y 2 zero-days activamente explotados"
categoria: ciberseguridad
subcategoria: vulnerabilidad
relevancia: 5
fecha-noticia: 2026-04-14
fuente: "BleepingComputer / Tenable / KrebsOnSecurity"
url-fuente: "https://www.bleepingcomputer.com/news/microsoft/microsoft-april-2026-patch-tuesday-fixes-167-flaws-2-zero-days/amp/"
tags: [patch-tuesday, microsoft, zero-day, CVE, windows, sharepoint, defender, 2026, abril]
semana: 17
---

# Patch Tuesday Abril 2026: 167 vulnerabilidades y 2 zero-days activamente explotados

> **TL;DR:** Microsoft publica su segundo mayor Patch Tuesday de la historia con 167 CVEs corregidos, incluyendo dos zero-days en explotación activa que afectan a SharePoint Server y Microsoft Defender.

[[../Blog-Semana-17|← Volver al blog de la semana]]

---

## ¿Qué ha pasado?

El martes 14 de abril de 2026, Microsoft publicó su actualización mensual de seguridad (Patch Tuesday), que en esta ocasión ha resultado ser la segunda más grande de la historia de la compañía. Se han parcheado **167 vulnerabilidades** en productos como Windows, Office, SharePoint, Edge, Azure y Microsoft Defender.

Lo más urgente para los equipos de seguridad son dos vulnerabilidades **zero-day** que ya estaban siendo explotadas activamente en el mundo real antes de que Microsoft publicara el parche:

1. **CVE-2026-32201** — Spoofing en SharePoint Server
2. **CVE-2026-33825** — Escalada de privilegios en Microsoft Defender (alias: *BlueHammer*)

---

## Contexto técnico

### Desglose por tipo de vulnerabilidad

| Tipo | Cantidad |
|------|----------|
| Escalada de privilegios (EoP) | 94 |
| Divulgación de información | 21 |
| Ejecución remota de código (RCE) | 20 |
| Bypass de controles de seguridad | 13 |
| Denegación de servicio (DoS) | 10 |
| Spoofing | 9 |

### Desglose por severidad

| Severidad | Cantidad |
|-----------|----------|
| Crítica | 8 |
| Importante | 156 |
| Moderada | 2 |
| Baja | 1 |

---

### CVE-2026-32201 — SharePoint Server (Zero-Day en explotación activa)

| Campo | Valor |
|-------|-------|
| CVE | CVE-2026-32201 |
| Producto afectado | Microsoft SharePoint Server |
| Tipo | Spoofing / Validación de entrada incorrecta |
| CVSS (estimado) | ~8.8 (Alta) |
| Estado | **Zero-day explotado activamente** |

**¿Cómo funciona el ataque?**
Un atacante explota una validación incorrecta de entradas en SharePoint para suplantar la identidad de otro usuario. Una vez con esa identidad, puede acceder a documentos confidenciales y modificar información dentro de la plataforma corporativa. No se requiere autenticación previa en algunos vectores de ataque.

**Impacto real:** Filtraciones de documentos internos, modificación de registros corporativos, acceso a intranets empresariales.

---

### CVE-2026-33825 — Microsoft Defender (Zero-Day divulgado + *BlueHammer*)

| Campo | Valor |
|-------|-------|
| CVE | CVE-2026-33825 |
| Producto afectado | Microsoft Defender (todas las versiones) |
| Tipo | Escalada de privilegios (EoP) |
| CVSS (estimado) | ~7.8 (Alta) |
| Estado | **Divulgado públicamente antes del parche; exploit conocido como BlueHammer** |

**¿Cómo funciona el ataque?**
Aprovechando un error de control de privilegios en el proceso del agente de Defender, un atacante local puede elevar sus permisos hasta nivel **SYSTEM** (el más alto en Windows). Esto permite instalar malware, deshabilitar el propio antivirus, crear cuentas administrativas ocultas o cifrar el sistema para ransomware.

**Peligro especial:** El exploit *BlueHammer* fue publicado en foros de hacking antes de que Microsoft parcheara la vulnerabilidad (zero-day de conocimiento público), lo que da ventaja a los atacantes.

---

### Las 8 vulnerabilidades críticas

De las 8 críticas, 7 son **RCE (ejecución remota de código)** y 1 es DoS. Las RCE críticas permiten a un atacante ejecutar código arbitrario en el sistema sin autenticación, simplemente enviando una petición especialmente crafteada.

---

## ¿Por qué importa?

- **Escala masiva:** 167 CVEs en un solo martes es un volumen extraordinario. Indica que Microsoft ha acumulado deuda técnica de seguridad significativa o que el equipo de investigación ha hecho un barrido intenso.
- **SharePoint en el punto de mira:** SharePoint es el sistema documental de millones de empresas en todo el mundo. Una brecha aquí puede exponer datos confidenciales de empleados, clientes y proyectos estratégicos.
- **Defender vulnerado:** La ironía de que el antivirus de Windows sea vulnerable a escalada de privilegios es significativa. Si un atacante ya tiene acceso inicial, puede usar Defender como vector para escalar y persistir.
- **BlueHammer ya circulaba:** La existencia de un exploit público (BlueHammer) antes del parche significa que hay una ventana de exposición real. Cualquier organización que no aplicara mitigaciones intermedias estuvo en riesgo.

---

## ¿Qué se puede hacer?

**Acciones inmediatas:**
1. **Aplicar el Patch Tuesday de abril 2026** cuanto antes, priorizando sistemas con SharePoint y Defender.
2. Para SharePoint: revisar los logs de acceso y buscar autenticaciones anómalas o accesos inusuales a documentos.
3. Para Defender: verificar que el servicio está actualizado y monitorizar la creación de cuentas administrativas no autorizadas.
4. Activar **Microsoft Defender for Cloud** para detección proactiva de intentos de explotación de BlueHammer.
5. Segmentar el acceso a SharePoint y aplicar el principio de mínimo privilegio.

**Monitorización:**
- Buscar en los SIEM eventos relacionados con `CVE-2026-32201` y `CVE-2026-33825`.
- Implementar reglas de detección para el patrón de comportamiento de BlueHammer (escalada desde proceso de Defender).

---

## Relación con el Grado de Ciberseg. e IA

Esta noticia conecta directamente con varias asignaturas del grado:

- **Seguridad en Sistemas Operativos:** Los conceptos de escalada de privilegios (EoP) y niveles de integridad de Windows (SYSTEM, Admin, User) son fundamentales.
- **Seguridad en Redes y Aplicaciones Web:** Las vulnerabilidades de SharePoint (validación de entradas, spoofing) son ejemplos reales del OWASP Top 10 (A03 Injection, A07 Auth Failures).
- **Análisis de Vulnerabilidades:** El ciclo completo zero-day → explotación activa → divulgación → parche es el flujo estándar de gestión de CVEs que se estudia en la asignatura.
- **Respuesta a Incidentes:** Los pasos de detección, contención y mitigación de BlueHammer son un caso práctico de respuesta a incidentes.

> Consejo: Practica en un laboratorio con una VM Windows sin parchear. Puedes simular la escalada de privilegios con exploits de EoP disponibles en plataformas como HackTheBox o TryHackMe.

---

## Fuentes

- [BleepingComputer — Microsoft April 2026 Patch Tuesday fixes 167 flaws, 2 zero-days](https://www.bleepingcomputer.com/news/microsoft/microsoft-april-2026-patch-tuesday-fixes-167-flaws-2-zero-days/amp/)
- [Tenable — April 2026 Patch Tuesday addresses 163 CVEs](https://www.tenable.com/blog/microsofts-april-2026-patch-tuesday-addresses-163-cves-cve-2026-32201)
- [KrebsOnSecurity — Patch Tuesday, April 2026 Edition](https://krebsonsecurity.com/2026/04/patch-tuesday-april-2026-edition/)
- [XPoint Cybersecurity — Zero-Day en SharePoint](https://www.xpoint.cl/zero-day/microsoft-corrige-un-zero-day-en-sharepoint-y-otras-168-vulnerabilidades/)
- [CyberSecurityNews — Microsoft Patch Tuesday April 2026](https://cybersecuritynews.com/microsoft-patch-tuesday-april-2026/)

---

*Nota publicada el 2026-04-24 · Semana 17 · [[../Blog-Semana-17|Ver resumen semanal]]*
