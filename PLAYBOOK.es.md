# Construir la Carteira em Simulação

Vas a convertir las decisiones registradas en una tabla diaria de saldo, costos y caídas, junto con un índice mantenido durante el mismo período. El proceso es local y manual. Python 3.12.3 y Linux, verificados el 22/12/2026. El código y los archivos de ejemplo son gratuitos.

```text
Precios diarios + decisiones registradas → validación → efectivo y posiciones por día
                                                     → informe con referencia y costos
```

## Estructura de archivos

- `simulador.py` lee los archivos, contabiliza las operaciones e imprime el informe.
- `exemplos/precos.csv` contiene la serie ficticia de cuatro sesiones.
- `exemplos/manter.csv`, `girar.csv` y `tardio.csv` registran las reglas de ejemplo que ya se ejecutaron.
- `exemplos/relatorio-*.json` guarda el resultado de las tres simulaciones.
- `tests/test_simulador.py` verifica los cálculos y los límites de los datos de entrada.

## De la carpeta vacía al informe

1. 🧠 En una carpeta vacía, copia el código y los ejemplos que vas a usar.

   ```sh
   git clone https://github.com/inematds/carteira-em-simulacao.git origem
   mkdir laboratorio
   cp origem/simulador.py laboratorio/
   cp -r origem/exemplos origem/tests laboratorio/
   cd laboratorio
   python3 -m unittest discover -s tests -v
   ```

   Resultado esperado: 12 pruebas y `OK` (correcto). Antes de comenzar, ten en cuenta que las salidas del kit están en portugués.

2. 🧠 Lee `exemplos/precos.csv` y `exemplos/girar.csv` para ver los dos encabezados. Si vas a reconstruir el motor con Codex o Claude Code, usa esta instrucción.

   > Usa la biblioteca estándar de Python. Lee el precio diario de cada activo y las órdenes en CSV. Aplica una comisión fija a cada compra o venta. Valida el efectivo, la posición y el precio antes de ejecutar cada orden. Calcula el valor de la cartera cada día, compáralo con el índice mantenido e informa la caída respecto al saldo máximo anterior. Enumera las filas que no tienen un motivo registrado. Ejecuta las pruebas del proyecto. Las respuestas del kit están en portugués. Tradúcelas al español para la persona que lo usa.

3. ⚙️ Genera un informe y compáralo con el resultado conocido.

   ```sh
   python3 simulador.py --precos exemplos/precos.csv --decisoes exemplos/girar.csv --referencia REF --capital 1000 --custo 5 > resultado.json
   diff -u exemplos/relatorio-girar.json resultado.json
   ```

   Resultado esperado: `diff` termina sin diferencias. La cartera de ejemplo cierra en 1.230, el índice en 1.020 y las comisiones suman 20.

4. 🧠 Haz una copia de los CSV y prueba con otra comisión. Mantén los mismos precios, órdenes y capital para atribuir la diferencia a la comisión. Si una orden no se puede ejecutar, el programa se detiene e indica la fila del registro.

## Operación y diagnóstico

El kit se ejecuta cuando llamas al programa. Para archivar las simulaciones, redirige la salida a un archivo distinto para cada escenario. Los mensajes de error se envían a la salida de diagnóstico de la terminal. Si falta un precio, corrígelo en el CSV. Si el efectivo es insuficiente, revisa la cantidad o la regla registrada. Cualquier cambio que decidas hacer en un escenario queda registrado en el archivo de entrada y se puede verificar manualmente.
