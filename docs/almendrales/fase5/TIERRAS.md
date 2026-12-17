# Explanación y movimiento de tierras

**Estimación conceptual de la maqueta.** Con la planta baja como referencia ±0,00 m, la propuesta arroja unos **2.470 m³ de desmonte y 2.010 m³ de terraplén** sobre 3.220 m². El saldo geométrico es de unos **460 m³ de desmonte**. El sótano y la llegada al garaje concentran cerca del 77 % de la excavación. Los rellenos se concentran en los taludes de enlace, la terraza y los accesos.

La cifra sirve para comparar alternativas. El relieve de partida procede de SRTM GL1, con muestras espaciadas unos 25 × 31 m. Se desconocen la rasante exacta de la plataforma existente, la geometría de los bancales y la profundidad de roca. Antes de decidir sobre reutilización de tierras, transportes o cimentaciones se necesitan topografía de detalle, geotecnia y proyecto de contención y drenaje.

## Lectura de las láminas

| Implantación | Explanación | Secciones |
| --- | --- | --- |
| [![Implantación](../../../img/almendrales/implantacion-small.webp)](../../../img/almendrales/implantacion.jpg) | [![Explanación](../../../img/almendrales/explanacion-small.webp)](../../../img/almendrales/explanacion.jpg) | [![Secciones](../../../img/almendrales/secciones-small.webp)](../../../img/almendrales/secciones.jpg) |

- **Implantación.** El norte queda arriba. Los doce puntos remiten a las imágenes. La diana identifica la vista cenital y los conos señalan la dirección de las demás cámaras.
- **Explanación.** Las curvas representan el relieve de referencia a intervalos de 1 m. Ocre indica desmonte y azul grisáceo, terraplén. Un tono más intenso indica una diferencia de cota mayor. Los niveles de plataforma son acabados. En los vasos se indica el agua.
- **Secciones.** A–A recorre de norte a sur la casa, el sótano, la terraza y los vasos de la piscina y el rebose. B–B atraviesa de oeste a este las plazas, la glorieta, el jardín, la piscina y el muro oriental. La casa, que está al norte de ese corte, se dibuja en alzado al fondo. Ambas secciones conservan la misma escala horizontal y vertical. El detalle del desborde se amplía tres veces. La línea discontinua corresponde a SRTM y la trama identifica el volumen que se retiraría.

## Cálculo por zonas

Se comparan la superficie SRTM interpolada y la explanada de la maqueta, referidas al mismo cero local. El control en 961 nodos del paisaje sin modificar dio una diferencia numérica inferior a 0,001 m. Este control verifica la transformación de cotas, sin aportar precisión topográfica adicional.

Se toma una malla de 0,10 m dentro del lindero interpretado, limitada a las huellas y sus encuentros con el terreno. Cada celda de 0,01 m² se asigna a una sola zona. Si `d = cota SRTM − cota de asiento`, el desmonte suma `0,01 × máx(d, 0)` y el terraplén suma `0,01 × máx(−d, 0)`. Bajo el sótano y los vasos prevalece el fondo de excavación. Así se evita sumar primero el relleno de una plataforma y después el vaciado de ese mismo espacio.

| Zona de cálculo | Área (m²) | Desmonte (m³) | Terraplén (m³) |
|---|---:|---:|---:|
| Sótano y huella de la casa | 315,0 | 846,6 | 0,0 |
| Terraza, piscina y vaso de rebose | 286,2 | 3,9 | 482,6 |
| Pádel y borde de apoyo | 306,5 | 105,7 | 70,9 |
| Avenida, glorieta y enlaces al sur | 1.135,8 | 200,3 | 482,4 |
| Rampa, ramal, plazas y enlace oeste | 290,4 | 1.060,9 | 0,1 |
| Otros taludes y enlaces | 886,3 | 253,4 | 972,4 |
| **Total antes de redondear las partidas** | **3.220,2** | **2.470,7** | **2.008,3** |

Los decimales permiten contrastar las sumas de la maqueta. Las láminas redondean las partidas a unidades y la estimación principal a decenas. El área corresponde al ámbito de cálculo, sin implicar una medición de la parcela.

### Hipótesis de asiento

| Elemento | Acabado o lámina de agua (m) | Referencia utilizada para el movimiento de tierras (m) |
|---|---:|---|
| Casa | ±0,00 | Sótano de 30 × 10,50 m, pavimento a −3,15 y base de losa a −3,45 |
| Terraza | −0,45 | Apoyo a −0,727 fuera de los vasos |
| Piscina de 17 × 5 m | −0,478 | Fondo interior a −1,90 y asiento a −2,15 |
| Rebose de 17 × 1,25 m | −1,03 | Fondo interior a −1,65 y base a −2,15 |
| Pádel | +1,45 | Plataforma de 12,60 × 22,40 m con apoyo a +1,12 |
| Glorieta | −0,43 | Apoyo a −0,522 |
| Plazas | −1,442 | Apoyo 0,14 bajo la rasante |
| Portón y avenida | −6,86 a −0,43 | Apoyo de avenida 0,092 bajo el eje |
| Rampa | −1,442 a −3,115 | Apoyo 0,168 bajo el eje |

Las separaciones bajo los firmes son hipótesis geométricas de la escena. Los enlaces usan la superficie modelada entre huellas. Como control de signo, el relieve interpolado en el centro de la casa queda aproximadamente a −0,76 m, frente a una base a −3,45 m. En el centro de la piscina queda a −3,09 m, frente a una base a −2,15 m. El primer punto requiere excavación en este modelo y el segundo requiere apoyo sobre relleno.

### Contenciones y agua

- En la rampa, las alturas máximas entre rasante de eje y coronación son 6,08 m al exterior y 3,06 m al interior. El pequeño bombeo lateral puede añadir hasta 0,011 m respecto al borde. En las plazas, el máximo sobre pavimento alcanza 4,45 m y el corte B–B intercepta 4,36 m.
- El muro oriental de la terraza se representa desde −6,17 hasta −0,489 m, con 5,68 m totales. La altura expuesta depende del talud definitivo.
- El agua cae 0,552 m al vaso inferior. El muro frontal del rebose mide 0,30 m de espesor y 1,20 m de altura total, con coronación a −0,95 m. Su armado, cimentación, estanqueidad y capacidad hidráulica quedan pendientes de dimensionamiento.
- La propuesta incluye canales laterales en avenida y rampa, drenaje anular en la glorieta y rejillas transversales junto al portón y en ambos extremos de la rampa. Falta verificar caudales, trazado de colectores y punto de evacuación.

### Pendientes longitudinales

[![Rasantes de avenida, enlace con las plazas y rampa del garaje](perfiles.jpg)](perfiles.jpg)

| Tramo | Máximo en la maqueta |
|---|---:|
| Avenida de unos 71,15 m, eje y bordes | 9,92 % |
| Ramal entre glorieta y plazas, eje | 14,54 % |
| Borde norte del ramal | 14,93 % |
| Bordillo curvo del sobreancho de giro, radio 3,93 m | 14,60 % |
| Rampa al garaje, eje y bordes | 14,75 % |

La rampa de unos 17,18 m tiene 4,50 m de anchura nominal y una curva de 5,95 m de radio al eje. La pendiente longitudinal del eje en la curva se reduce al 9,05 % para limitar el borde interior a aproximadamente 14,55 %. Se intercalan acuerdos de 1,60 m en los extremos y de 0,85 m en las tangencias. El ensanche de entrada tiene su propio perfil de borde. Las cifras corresponden a las líneas descritas, sin verificar todas las trayectorias posibles, el gradiente compuesto de cada punto, los bajos de vehículos o el cumplimiento normativo.

## Sensibilidad y comprobaciones pendientes

Repetir el cálculo con una malla de 0,20 m da 2.463 m³ de desmonte y 2.014 m³ de terraplén. El cambio es inferior al 0,4 % en cada volumen. La incertidumbre dominante es el relieve real. Con la misma huella, una variación uniforme de 0,50 m respecto a la casa cambia el saldo en unos 1.610 m³. Este ensayo de sensibilidad no representa un intervalo de confianza.

| Escenario del terreno respecto de la propuesta | Saldo aproximado |
|---|---:|
| 0,50 m más bajo | 1.150 m³ de terraplén |
| Relieve de referencia | 460 m³ de desmonte |
| 0,50 m más alto | 2.070 m³ de desmonte |

Quedan fuera del cómputo las holguras de obra, los cimientos y zanjas adicionales, el desbroce, la tierra vegetal, el esponjamiento, la compactación y el descarte de materiales. Conviene levantar primero las cotas del camino, las plazas, el bancal de la casa y el borde oriental. Con ellas se podrá revisar el nivel de la terraza y valorar si conviene escalonar las contenciones de mayor altura.

## English summary

The conceptual grading model gives about **2,470 m³ of cut and 2,010 m³ of fill**, with approximately **460 m³ net cut** over 3,220 m². The ground floor is the local datum. Section A–A cuts through the house, the pool and its overflow channel. Section B–B runs through the parking area, turning circle and pool, with the villa shown in elevation beyond the cut.

The 0.10 m integration grid interpolates SRTM samples spaced roughly 25 × 31 m apart. Raising or lowering the terrain by 0.50 m relative to the design shifts the balance by around 1,610 m³. Reuse, haulage and foundation decisions require a site survey, geotechnical investigation and engineered retaining and drainage design.
