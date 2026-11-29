---
title: Entre el humano y la IA hay un espacio
subtitle: Se llama supervisión humana.
date: 2026-11-29
original: https://www.linkedin.com/pulse/between-human-machine-space-esmeralda-garc%C3%ADa-xeqpe/
original_title: Between Human and Machine There Is a Space
image: /assets/blog/entre-el-humano-y-la-ia-hay-un-espacio.jpg
description: Entre el humano que decide y la máquina que ejecuta hay un espacio. Se llama supervisión humana, se puede poner a prueba y ya se ejerce.
---

**¿Y si la respuesta no estuviera ni en el humano ni en la máquina, sino en lo que ocurre entre los dos?**

Entre el humano que decide y la máquina que ejecuta **hay un espacio**. Es el lugar desde el que se dirige un modelo de IA mientras trabaja: donde alguien ve que sus respuestas se desvían, se da cuenta de que ha cambiado la tarea sin avisar, lo detiene antes de que un error se convierta en una decisión y lo devuelve a su rumbo.

Ese espacio tiene nombre: **supervisión humana**. Y se puede comprobar quién sabe ejercerla.

La regulación ya la exige. El [artículo 14 del Reglamento Europeo de IA](https://artificialintelligenceact.eu/article/14/) pide que los sistemas de alto riesgo puedan ser **supervisados de forma efectiva por personas físicas** mientras se usan, y que esas personas entiendan las limitaciones del sistema, no se fíen en exceso de lo que produce y puedan intervenir o detenerlo. **No define qué competencia exige eso.**

Propongo cómo hacerlo: **una prueba en directo, a ciegas y con placebo** que distinga entre estar presente y supervisar. Y una medición de algo que hoy nadie mide: **cómo cambia con el tiempo el criterio de quien supervisa**.

## Lo que ocurre en ese espacio

No es escribir instrucciones ni entrenar modelos. Es **dirección en tiempo real**: leer lo que el modelo hace mientras lo hace, y decidir cuándo dejarlo seguir, cuándo corregirlo y cuándo pararlo.

Es una competencia, y exige **conocer a los dos lados: cómo se comportan los modelos y cómo se comportan las personas**. Quien solo conoce uno no puede estar en medio. Como toda competencia, se tiene o no se tiene, y se puede poner a prueba.

## La otra forma de estar en el espacio

Dirigir el modelo es una forma de ocupar ese espacio. Hay otra: **observar a los dos, al humano y a la máquina, y acercarlos**. Ver cómo trabaja la persona con el modelo, dónde no se entienden, dónde uno arrastra al otro, y corregir la relación entre ambos mientras ocurre.

A eso lo llamo **entrenamiento a humanos**. La industria entrena modelos. Aquí se entrena a la persona que trabaja con ellos, desde el mismo espacio y con la misma exigencia: también se puede comprobar si la persona entrenada mejora el resultado frente a la línea base y frente al placebo.

## Un ejemplo

Un empresario empezó con un uso de la IA dependiente de asistencia y una madurez técnica baja. Trabajaba con ChatGPT. El caso se eligió precisamente por ese punto de partida: **una persona sin práctica previa frente a un modelo de frontera**, la mayor distancia posible entre los dos lados.

El entrenamiento consistió en estar en medio. Observar cómo trabajaba él, cómo gestionaba y cómo comprendía lo que el modelo le devolvía, y observar a la vez cómo se comportaba el modelo con él. No se corregía a uno ni a otro por separado. **Lo que se dirigía era la relación entre los dos.**

Tras 90 horas de entrenamiento dirigido, su índice operativo pasó **de 18,2 a 73,6 sobre 100**. Llegó a dirigir sistemas basados en IA, detectar desviaciones, recuperar estados válidos, validar resultados y transferir lo aprendido a problemas nuevos. [Las mediciones de esa primera fase están publicadas](https://www.linkedin.com/pulse/august-2026-frome-one-case-01-closing-first-phase-adoption-garc%C3%ADa-qjrie/).

Tres meses después **trabaja solo**. Ha desarrollado una coadaptación sólida con el modelo: reconoce sus cambios más sutiles y lo devuelve por sí mismo a la tarea. La persona que estaba en medio ya no hace falta, y ese es el objetivo del entrenamiento a humanos. Esta segunda fase se documentará en la próxima entrega.

> No se corrigió ni al modelo ni a la persona por separado. Lo que se dirigió fue la relación entre los dos.

Eso es lo que aparece cuando se observa a los dos a la vez, y lo que queda oculto cuando se observa a uno solo.

## Por qué hoy no se ve

Hoy la supervisión se deduce de dos cosas.

La primera son las **credenciales**. Títulos, publicaciones e historial muestran que alguien ha estudiado cómo se comportan los modelos. No muestran que esa misma persona sepa dirigir uno en operación. La disciplina es más joven que cualquier título que pudiera acreditarla.

Los criterios de base que la [Oficina Europea de IA](https://digital-strategy.ec.europa.eu/en/library/requirements-qualified-independent-external-evaluators-general-purpose-ai-models) ha fijado para los evaluadores externos de modelos de propósito general se apoyan en ese mismo historial publicado: preprints, artículos revisados por pares e informes de modelos.

La segunda es la **presencia**. Si hay una persona en el circuito, se da por hecho que hay supervisión. Pero una persona que aprueba todo lo que produce el modelo está presente, no supervisando.

Ninguna de las dos pone a prueba el espacio en sí. **Por eso parece vacío aunque esté ocupado.**

La investigación sobre el cumplimiento de los requisitos de supervisión apunta al mismo hueco. [Langer, Lazar y Baum](https://arxiv.org/abs/2504.03300) describen las listas de verificación como eficientes pero propensas a **tratar la supervisión como una función tecnológica que hay que verificar**, mientras que la prueba empírica muestra si de verdad funciona.

## La prueba

Cuatro condiciones sobre las mismas tareas:

1. El modelo trabaja sin supervisor.
2. Una persona supervisa en directo.
3. Se aplica un procedimiento de supervisión escrito, sin persona.
4. Un supervisor placebo interviene tantas veces como la persona, con indicaciones sin contenido.

Las tareas tienen una respuesta correcta oculta y se sellan de antemano. Un auditor puntúa los resultados sin saber qué condición los produjo. Quien diseñó el método no lo puntúa.

El resultado se lee con sencillez. Si la persona no lo hace mejor que el placebo, ha demostrado presencia, no supervisión. Si el procedimiento escrito lo hace tan bien como la persona, la supervisión cabe en un papel y la persona no es la salvaguarda. **Solo la mejora de la persona frente a la línea base y frente al placebo demuestra que el espacio se está ejerciendo.**

## Quien supervisa también cambia

Quien permanece mucho tiempo entre el humano y la máquina acaba cambiando. Adopta el vocabulario del sistema, sus umbrales y su idea de lo que es normal. Los contratos, la rotación y los periodos de enfriamiento limitan cuánto dura esa exposición. **No muestran si el criterio se ha movido.**

Los marcos actuales de evaluación independiente e integrada, como los [principios de Apollo Research](https://www.lesswrong.com/posts/jD32DPYdZEcyLZqto/principles-for-embedded-evaluations) para evaluadores integrados y las condiciones mínimas de funcionamiento AEF-1 del [AI Evaluator Forum](https://aievaluatorforum.org/AEF_1_Minimum_Operating_Conditions_for_Independent_Third_Party_AI_Evaluations.pdf), protegen la independencia mediante la propiedad, los contratos y el pago. **Ninguno mide si el criterio del evaluador deriva.**

Propongo medirlo mientras dura el trabajo: un conjunto sellado de casos que se vuelve a puntuar a intervalos frente a un panel que nunca ha estado dentro, casos con un problema conocido colocados sin aviso, y la publicación del resultado junto con los hallazgos.

## Lo que hace falta para empezar

Para estudiar cómo cambia el criterio de quien supervisa hace falta un registro largo, continuo y verificable de una persona dirigiendo modelos de frontera: grabaciones con huella de integridad, en custodia independiente y cotejable. **Ese registro ya existe.** El preprint describe cómo usarlo.

## Estado

**Lo que es hecho:** el preprint, publicado el 28 de noviembre de 2026, y las mediciones de la primera fase del caso anterior.

**Lo que es propuesta:** la prueba y la medición de la deriva. Ninguna la ha realizado todavía un tercero.

> Entre el humano y la IA hay un espacio. Se llama supervisión humana. Se puede poner a prueba, y ya se ejerce.

Preprint: *The Overseer Is Also a Variable: Testing Competence and Measuring Drift in Human Oversight of Frontier AI Models*. [https://doi.org/10.5281/zenodo.24636620](https://doi.org/10.5281/zenodo.24636620)
