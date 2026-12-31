# El virrey Apodaca propone tomar Nueva Orleans y la Luisiana (México, 30 de abril de 1818)

[English version](README.md)

Archivo General de Indias, **ESTADO,32,N.10** ([PARES 64073](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/64073), imagen 7). Carta n.º 48 de Juan Ruiz de Apodaca, virrey de Nueva España, al ministro de Estado (José García de León Pizarro, según la ficha del archivo). Es el ejemplar marcado «Duplicado».

**En pocas palabras.** El virrey avisa de los planes de los generales de Napoleón refugiados en Estados Unidos. El resumen al margen dice que «propone el medio de inutilizarlos», pero no cuál. El medio está solo en el pasaje en cifra: **hacerse dueños de Nueva Orleans y de toda la Luisiana, por tratado o por las armas**.

**La clave y el descifrado no son nuestros.** Una mano de la época escribió cada letra encima de su número. Y Roberto Narváez ya señaló en 2022 que esta hoja lleva cifras del sistema de 1817 (abajo, «Trabajo anterior»). Aquí se copian los números y las letras, se comprueban y se publica el texto entero, en español y en inglés.

## Lectura

En negrita, lo que va en cifra. La puntuación y los acentos son nuestros.

> «…siendo en mi concepto el medio de acabar de una vez **con tantos gastos, recelos y cuidados, el hacernos dueños de Nueva Orleans y toda la Luisiana, ya por convenios políticos o por vía de armas, por ser aquel Estado** el principal punto de reunión de los perversos expatriados de Europa y América, el abrigadero de los corsarios y piratas que infestan nuestras costas del Seno Mexicano, y el centro de donde parten los armamentos, proyectos y maquinaciones contra las posesiones de S. M. limítrofes de dicho Estado.»

Las letras, tal como están escritas, sin separar: `contantosgastosrecelosycuidadoselhacernosdueñosdenuevaorleansytodalaluisianayaporconveniospoliticosoporviadearmasporseraquelestado`.

## La clave

Una letra por número y un número por letra. Son 130 números, 20 distintos.

| Letra | Número | Veces | Letra | Número | Veces |
|:-:|:-:|:-:|:-:|:-:|:-:|
| a | 1235 | 16 | ñ | 87 | 1 |
| c | 20 | 6 | o | 1238 | 18 |
| d | 25 | 7 | p | 41 | 4 |
| e | 1236 | 13 | q | 52 | 1 |
| g | 30 | 1 | r | 100 | 8 |
| h | 805 | 1 | s | 114 | 14 |
| i | 1223 | 7 | t | 57 | 6 |
| l | 305 | 7 | u | 1239 | 5 |
| m | 306 | 1 | v | 77 | 3 |
| n | 92 | 8 | y | 63 | 3 |

- No salen en este pasaje la b, la f, la j, la x ni la z: sus números no los da esta hoja.
- Las vocales van casi seguidas: 1235 a, 1236 e, 1238 o, 1239 u. Para la i se esperaría 1237, pero la hoja dice **1223** las siete veces. No sabemos si es un error del secretario o la clave era así.

## La cifra, renglón a renglón

```
c    o    n    t    a
20   1238 92   57   1235

n    t    o    s    g    a    s    t    o    s    r
92   57   1238 114  30   1235 114  57   1238 114  100

e    c    e    l    o    s    y    c    u    i    d
1236 20   1236 305  1238 114  63   20   1239 1223 25

a    d    o    s    e    l    h    a    c    e
1235 25   1238 114  1236 305  805  1235 20   1236

r    n    o    s    d    u    e    ñ    o    s
100  92   1238 114  25   1239 1236 87   1238 114

d    e    n    u    e    v    a    o    r    l
25   1236 92   1239 1236 77   1235 1238 100  305

e    a    n    s    y    t    o    d    a    l    a
1236 1235 92   114  63   57   1238 25   1235 305  1235

l    u    i    s    i    a    n    a    y
305  1239 1223 114  1223 1235 92   1235 63

a    p    o    r    c    o    n    v    e    n
1235 41   1238 100  20   1238 92   77   1236 92

i    o    s    p    o    l    i    t    i
1223 1238 114  41   1238 305  1223 57   1223

c    o    s    o    p    o    r    v    i    a
20   1238 114  1238 41   1238 100  77   1223 1235

d    e    a    r    m    a    s    p    o    r
25   1236 1235 100  306  1235 114  41   1238 100

s    e    r    a    q    u    e    l    e
114  1236 100  1235 52   1239 1236 305  1236

s    t    a    d    o
114  57   1235 25   1238
```

## Qué está comprobado y qué no

- **Comprobado:** en los 130 números no hay ninguna excepción: cada uno lleva siempre la misma letra (`python3 -I analisis/comprobar.py .`).
- **Comprobado:** solo hay cifra en la imagen 7. Las otras 59 están en claro o en blanco; las hemos visto en miniatura, no leídas enteras.
- **Comprobado:** dos letras están corregidas con tinta en el original, la o de «con» y la u de «dueños». Sus números confirman la corrección.
- **Inferido:** el último número del renglón 7 es 1235. El borde de la imagen corta la cifra final, pero encima se lee la a.
- **Inferido:** las letras las puso el destinatario al recibir la carta. No hay nota que lo diga.
- **NO VERIFICADO:** que la clave coincida con la del sistema de 1817 que estudia Narváez. No hemos visto su libro ni el documento de México.
- **NO VERIFICADO:** si es la misma que el alfabeto que publicó Guillermo Lohmann Villena para otra carta de Apodaca de 1818, al ministro de la Guerra. No lo hemos comparado.
- La copia es de un modelo de IA (Claude), con las letras a la vista y mirada dos veces. Nadie experto la ha revisado.

## Trabajo anterior

- **Roberto Narváez**, «Sobre dos “tablas esteganográficas”. Nueva contribución a la historia de la criptografía en México durante el siglo XIX», *Historia Mexicana* 71-3 (2022), [doi 10.24201/hm.v71i3.4365](https://doi.org/10.24201/hm.v71i3.4365). La nota 28 cita esta carta, con fecha de 6 de marzo de 1818, y dice que su folio 7 lleva cifras hechas con un sistema de sustitución simple preparado en 1817 por orden del Ministerio de la Guerra. Según la ficha del archivo, el 6 de marzo es la fecha de uno de los anexos (el convenio con los indios «Taucahue»); la carta es del 30 de abril. El sistema lo estudia en *Criptografía diplomática, política y militar en México, 1813-1926* (2019), cap. I, secc. 3.
- **Cyphersolver** tenía la carta en su catálogo (entrada 4412), sin localizar la cifra.
- No hemos encontrado el texto de este pasaje publicado. Puede estar en el libro de Narváez, que no hemos podido consultar.

Fuente: Ministerio de Cultura, Archivo General de Indias, ESTADO,32,N.10 (PARES, libre reproducción). La imagen no se reproduce aquí.
