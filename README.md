# Viceroy Apodaca proposes taking New Orleans and Louisiana (Mexico City, 30 April 1818)

[Versión en español](README.es.md)

Archivo General de Indias, **ESTADO,32,N.10** ([PARES 64073](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/64073), image 7). Letter no. 48 of Juan Ruiz de Apodaca, viceroy of New Spain, to the minister of State (José García de León Pizarro, by the archive's record). This is the copy marked "Duplicado".

**In short.** The viceroy reports on the plans of Napoleon's generals who had taken refuge in the United States. The summary in the margin says that he "proposes the way to make them harmless", but not which way. The way is only in the cipher passage: **to become masters of New Orleans and all Louisiana, by treaty or by force of arms**.

**The key and the decipherment are not ours.** A hand of the time wrote each letter above its number. And Roberto Narváez had already noted in 2022 that this leaf has numbers of the system of 1817 (see "Earlier work"). Here we copy the numbers and the letters, check them, and give the whole text in Spanish and in English.

## Reading

In bold, the part in cipher. Punctuation and accents are ours.

> «…siendo en mi concepto el medio de acabar de una vez **con tantos gastos, recelos y cuidados, el hacernos dueños de Nueva Orleans y toda la Luisiana, ya por convenios políticos o por vía de armas, por ser aquel Estado** el principal punto de reunión de los perversos expatriados de Europa y América, el abrigadero de los corsarios y piratas que infestan nuestras costas del Seno Mexicano, y el centro de donde parten los armamentos, proyectos y maquinaciones contra las posesiones de S. M. limítrofes de dicho Estado.»

> "…the way to put an end once and for all **to so many expenses, fears and cares being, in my view, to make ourselves masters of New Orleans and all Louisiana, whether by political agreements or by force of arms, since that State is** the main meeting place of the wicked expatriates of Europe and America, the shelter of the corsairs and pirates who infest our coasts of the Gulf of Mexico, and the centre from which the armaments, projects and plots set out against His Majesty's possessions that border on the said State."

The letters as written, without breaks: `contantosgastosrecelosycuidadoselhacernosdueñosdenuevaorleansytodalaluisianayaporconveniospoliticosoporviadearmasporseraquelestado`.

## The key

One letter for each number and one number for each letter. There are 130 numbers, 20 of them different.

| Letter | Number | Times | Letter | Number | Times |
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

- The letters b, f, j, x and z do not occur in this passage, so this leaf does not give their numbers.
- The vowels are almost in sequence: 1235 a, 1236 e, 1238 o, 1239 u. For i one would expect 1237, but the leaf has **1223** all seven times. We do not know whether this is a slip of the clerk or the key was so.

## The cipher, line by line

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

## What is checked and what is not

- **Checked:** among the 130 numbers there is no exception: each one always has the same letter (`python3 -I analisis/comprobar.py .`).
- **Checked:** only image 7 has cipher. The other 59 are in clear or blank; we saw them as small images and did not read them in full.
- **Checked:** two letters are corrected in ink in the original, the o of "con" and the u of "dueños". Their numbers confirm the correction.
- **Inferred:** the last number of line 7 is 1235. The edge of the image cuts the final digit, but the a above it is clear.
- **Inferred:** the letters were added when the letter was received. No note says so.
- **NOT VERIFIED:** that the key is the one of the 1817 system studied by Narváez. We have not seen his book or the document in Mexico.
- **NOT VERIFIED:** whether it is the alphabet that Guillermo Lohmann Villena published for another letter of Apodaca of 1818, to the minister of War. We have not compared them.
- The copy was made by an AI model (Claude), with the letters in view, and looked at twice. No expert has checked it.

## Earlier work

- **Roberto Narváez**, "Sobre dos 'tablas esteganográficas'. Nueva contribución a la historia de la criptografía en México durante el siglo XIX", *Historia Mexicana* 71-3 (2022), [doi 10.24201/hm.v71i3.4365](https://doi.org/10.24201/hm.v71i3.4365). Note 28 cites this letter, with the date 6 March 1818, and says that its folio 7 has numbers made with a simple substitution system prepared in 1817 by order of the Ministry of War. By the archive's record, 6 March is the date of one of the enclosures (the agreement with the "Taucahue" Indians); the letter is of 30 April. He studies the system in *Criptografía diplomática, política y militar en México, 1813-1926* (2019), ch. I, sect. 3.
- **Cyphersolver** had the letter in its catalogue (entry 4412), without the place of the cipher.
- We found no publication of the text of this passage. It may be in Narváez's book, which we could not consult.

Source: Ministerio de Cultura, Archivo General de Indias, ESTADO,32,N.10 (PARES, free reproduction). The image is not reproduced here.
