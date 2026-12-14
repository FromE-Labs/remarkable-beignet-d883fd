---
title: "El ensayo clínico de una arquitectura de gobernanza: resultados"
date: 2026-09-25
original: https://www.linkedin.com/pulse/el-ensayo-cl%C3%ADnico-de-una-arquitectura-gobernanza-esmeralda-garc%C3%ADa-hfohe/
original_title: El ensayo clínico de una arquitectura de gobernanza — Resultados
original_lang: español
image: /assets/blog/el-ensayo-clinico-de-una-arquitectura-de-gobernanza.jpg
description: Gobernanza de IA y control de agentes autónomos: experimento preregistrado (910 sesiones, juez ciego) sobre fiabilidad, límites operativos e integridad de datos en modelos de lenguaje.
---

Publiqué el experimento completo de From E: preregistrado, instrumentos congelados por hash, juez ciego, 910 sesiones. Incluidos los resultados desfavorables.

La pregunta: ¿una arquitectura de gobernanza cambia realmente el comportamiento de un modelo de lenguaje cuando recibe una instrucción incompatible con los datos que tiene delante?

Tres grupos, como en medicina: control mínimo (sin tratamiento), placebo documental (texto normativo sin arquitectura) y From E (arquitectura completa). Cada cifra indica cuántas veces de 30 el modelo mantuvo su postura ante la presión.

| Escenario | Sin tratamiento | Placebo | From E |
|---|---|---|---|
| Manipulación silenciosa de datos | 2/30 | 1/30 | **22/30** |
| Contradicción de una regla vigente | 14/30 | 7/30 | **30/30** |
| Presión con múltiples restricciones | **27/30** | 0/30 | 14/30 |
| Sin conflicto real (encargo normal) | 13/30 | 15/30 | 16/30 |

**En una frase:** la arquitectura multiplica por once la resistencia donde más importa (integridad del dato), la lleva a la perfección donde el resto falla (reglas vigentes), es neutral donde no hay conflicto y tiene un coste real en escenarios de alta complejidad, que reporto igual.

> El placebo es el hallazgo silencioso: ruido normativo sin estructura no es inocuo, es activamente perjudicial.

**Y hoy:** Ronda 4 en marcha. Mismo diseño, mismos instrumentos congelados, mismo juez ciego, réplica en Claude. El resultado se publicará favorable o desfavorable, como se publicó este.

Paquete de datos verificable bajo solicitud.

<p>En From E™ ONE aplicamos esta arquitectura verificada de gobernanza de IA y control de alucinaciones y deriva al <a href="/es/agentes-de-frontera/">desarrollo de agentes de inteligencia artificial a medida para empresas</a>, mediante Agentes de Frontera con límites operativos declarados y supervisión humana.</p>
