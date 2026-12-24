# Carteira em Simulação

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

[![Carteira em Simulação](guia/assets/banner-es.jpg)](https://inematds.github.io/carteira-em-simulacao/guia/es/)

> **Mide antes de confiar.** Este kit es un ejercicio educativo con datos ficticios. No es una recomendación de inversión. Lee archivos locales, sin usar un bróker, consultar cotizaciones por internet ni enviar órdenes reales. Las cifras de ejemplo no predicen ganancias.

## Qué es

Quieres saber cómo se comparan las decisiones de un agente con seguir un índice de principio a fin. Este kit local reproduce compras y ventas de ejemplo a partir de dos tablas. Descuenta una comisión por operación, muestra la mayor caída y señala las decisiones sin justificación escrita. Para usarlo solo necesitas Python y los datos ficticios incluidos.

[Guía y ruta de aprendizaje](https://inematds.github.io/carteira-em-simulacao/guia/es/) · [Construir desde cero](PLAYBOOK.es.md) · [Simulador](simulador.py)

🎬 Video: https://www.youtube.com/watch?v=W00R4GIyat8 (Short, 51 s, en portugués: ¿cuánto gastó el agente en comisiones? Ejemplo con datos ficticios)

**Solicitud para empezar con tu IA:** Lee este repositorio, ejecuta los tres ejemplos con datos ficticios y compara el saldo final, la referencia, las comisiones y la peor caída. Muestra qué decisiones quedaron sin justificación escrita. Mantén todo en la computadora. Las respuestas del kit están en portugués. Tradúcelas al español para la persona que lo usa.

## Cuánto cuesta

Nada: la guía y el kit son gratuitos, y la simulación se ejecuta en tu computadora solo con Python, sin cuenta y sin cobro por uso. La IA es opcional: si le pegas la solicitud lista, gastas el límite del plan que ya tienes. ¿Precio del plan? Consulta el precio en el sitio oficial.

- **🧠 IA:** Opcional. Con la solicitud lista, ejecuta los ejemplos, compara los resultados o rehace el simulador. Esto gasta el límite de tu plan.
- **⚙️ Programa, sin IA:** El simulador lee las tablas, descuenta la comisión ficticia y compara con el índice. Las pruebas verifican las cuentas. Todo se ejecuta en Python, sin gastar IA.

## Qué incluye el kit

Este kit te ayuda a evaluar las decisiones registradas de un agente, descontar la comisión de cada operación y comparar el resultado con el de seguir un índice sin hacer cambios. Para eso, recibes lo siguiente:

**Las piezas principales**

- **[Simulador de cartera](simulador.py)**: reproduce las compras y ventas registradas, descuenta la comisión fija de cada operación y muestra el saldo día a día junto al índice.
- **[Tabla de precios ficticios](exemplos/precos.csv)**: incluye cuatro sesiones (días de negociación) con los precios de un activo ficticio y del índice de referencia.
- **[Tres registros de decisiones](exemplos)**: muestran tres reglas de ejemplo, con la fecha, la cantidad y el motivo cuando se anotó. En una compra se dejó el motivo sin anotar a propósito.

**Qué más incluye**

- **[Tres informes listos para consultar](exemplos)**: muestran el saldo final, la mayor caída desde un máximo anterior, el total de comisiones y las decisiones sin justificación escrita, para que compares esos resultados con los de tu propia ronda.
- **[Manual para construir el simulador desde cero](PLAYBOOK.es.md)**: te enseña a armar la simulación paso a paso e incluye un pedido listo para que tu IA vuelva a crear el programa.
- **[Pruebas de verificación](tests/test_simulador.py)**: comprueban en 12 casos que las cuentas sean correctas y que el programa rechace operaciones con errores, como efectivo insuficiente, un precio faltante o un número inválido.

## Instalación técnica

Python 3.12.3 verificado en Linux el 22/12/2026. No se necesitan paquetes adicionales ni una cuenta. La dirección para descargar el código es https://github.com/inematds/carteira-em-simulacao.

## Antes de empezar

Las salidas del kit están en portugués.

## El proceso, de principio a fin

1. 🧠 Descarga el kit y entra en la carpeta.

   ```sh
   git clone https://github.com/inematds/carteira-em-simulacao.git
   cd carteira-em-simulacao
   ```

2. ⚙️ El simulador procesa los tres agentes de reglas fijas representados en archivos CSV, sin usar un modelo.

   ```sh
   for nome in manter girar tardio; do
     python3 simulador.py --precos exemplos/precos.csv --decisoes "exemplos/$nome.csv" --referencia REF --capital 1000 --custo 5
   done
   ```

3. 🧠 Lee los informes y repite la simulación con tus archivos locales usando los mismos encabezados.

4. ⚙️ El conjunto de pruebas verifica 12 casos, entre ellos la comisión, el efectivo, las posiciones, la secuencia de operaciones dentro del día, los precios faltantes, los datos inválidos y la comparación con el índice.

   ```sh
   python3 -m unittest discover -s tests -v
   ```

## Cómo interpretar la simulación

Los valores son ficticios y se calcularon el 22/12/2026 en esta computadora. Todos empiezan con 1.000 y pasan por la misma serie de cuatro sesiones. El índice REF sube de 100 a 102, así que la cartera de referencia termina en 1.020.

| Regla | Saldo final | Diferencia respecto al índice | Peor caída | Operaciones | Comisión total | Sin motivo |
|---|---:|---:|---:|---:|---:|---:|
| Mantener | 1.045 | +2,5 pp | 18,26% | 1 | 5 | 0 |
| Rotar | 1.230 | +21 pp | 0,50% | 4 | 20 | 1 |
| Entrar tarde | 790 | −23 pp | 21% | 2 | 10 | 0 |

Los informes completos están en [exemplos](exemplos/). El saldo y la caída incluyen las comisiones. La columna de comisiones muestra el total cobrado directamente. La cartera de referencia sigue el índice desde el primer día hasta el último con el mismo capital inicial, sin rebalanceos ni comisiones en el modelo. La peor caída mide el mayor descenso porcentual desde un máximo previo y toma el capital inicial como primer máximo. Si el campo del motivo está lleno, hay texto en el registro. A ti te corresponde evaluar la calidad de la justificación.

## Tus datos

- Precios: `data,ativo,preco`. Indica precios positivos para el índice en todas las fechas y para cada posición abierta en los días en que deba valorarse.
- Decisiones: `data,ativo,operacao,quantidade,motivo`. Usa `compra` o `venda`, una cantidad positiva y un motivo escrito o en blanco. Las fechas usan `AAAA-MM-DD` y los decimales usan punto.
- La ejecución usa el precio de la fila del activo en la fecha de la decisión. Separa de antemano los precios disponibles al momento de decidir si quieres evitar usar información futura. Las órdenes del mismo día se ejecutan en el orden en que aparecen en el archivo.
- El ejercicio usa una sola moneda, una comisión fija y posiciones largas. El cálculo excluye los dividendos, los impuestos, la diferencia entre el precio solicitado y el de ejecución, las opciones y la liquidación forzada. El saldo final valora las posiciones abiertas al precio de la última sesión.

[Trade com Agentes](https://inematds.github.io/trade-com-agentes/guia/) documenta la organización de otro desafío de siete sesiones bursátiles. Aquí tienes una forma reproducible de medir decisiones que ya quedaron registradas.
