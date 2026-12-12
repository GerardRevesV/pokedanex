# Guió de les diapositives

*Versió 1, 12 de desembre del 2026. Text exacte de cada diapositiva i
notes per a qui parla. Totes les xifres surten del treball definitiu
(30 de novembre del 2026); entre parèntesis, el capítol on són.*

## Decisions preses

- **Estil:** fons fosc, com la web (`#0e1116`), text blanc i un sol color
  d'accent, el rosa de l'expansió 151 que es veu a les captures. Xifres
  molt grans i una sola idea per diapositiva.
- **Demostració:** la fa l'Edanna en directe amb la web publicada. No hi
  ha vídeo de reserva.
- **Si la web no s'obre:** al final hi ha set diapositives amb captures
  (R1–R7) que segueixen el mateix recorregut, per explicar-ho igualment.
- **Durada:** 15 diapositives, uns 13 minuts (el màxim són 15).

## Les 15 diapositives

Les notes no són per llegir: són el que s'ha d'explicar amb paraules
pròpies. La rúbrica penalitza llegir.

### 1. Portada — 0:20

**Text:**
> **Vibe coding**
> Fer una web sense saber programar
> Edanna Reves Blanco · 2n de batxillerat A
> Tutora: Rosa Martínez · Maristes Anna Ravell

**Imatge:** la captura `02-graella.jpg` enfosquida, de fons.

**Notes:** saludar, dir el nom i el títol. Res més.

### 2. El ganxo — 0:40

**Text:**
> **0**
> línies de codi escrites per mi

**Notes:** «Aquesta web té unes 8.100 línies de codi. Jo n'he escrit
zero. I no perquè algú altre les hagi escrit per mi: les ha escrit una
intel·ligència artificial. Avui us explico si això funciona de debò.»

### 3. Què és el *vibe coding* — 1:00

**Text:**
> **Dir què vols, amb paraules. La màquina escriu el codi.**
> 2 de febrer del 2025 · Andrej Karpathy li posa nom
> Novembre del 2025 · paraula de l'any del diccionari Collins
> En català: *programació per intenció* (TERMCAT)

**Notes:** fins fa poc, per tenir una web a mida calia aprendre a
programar o pagar algú. Ara hi ha un tercer camí. (Capítol 1.)

### 4. Per què no és evident — 0:50

**Text:**
> **45 %** del codi fet per IA té algun forat de seguretat *(Veracode, 2025)*
> **19 %** més lents: programadors experts treballant amb IA *(METR, 2025)*

**Notes:** la màquina escriu codi que funciona, però no sempre és de
fiar. I els programadors es pensaven que anaven més de pressa. Si això
els passa als professionals, què em passarà a mi, que no sé llegir el
codi? (Introducció i capítol 5.)

### 5. La hipòtesi — 0:50

**Text:**
> *Una persona que no sap programar pot crear una pàgina web útil si tot
> el codi l'escriu una intel·ligència artificial.*
>
> **Útil vol dir:**
> 1. Fa bé el que promet
> 2. La pot fer servir algú altre
> 3. És a l'abast

**Notes:** «útil» s'havia de definir abans de començar; si no, qualsevol
resultat es podria donar per bo. Aquestes tres condicions tornaran al
final.

### 6. Les regles del joc — 0:40

**Text:**
> **0** línies de codi meves
> **20 €** al mes com a màxim
> **Tot** apuntat

**Notes:** si hagués corregit a mà una sola coma, ja no se sabria què ha
fet la màquina i què he fet jo. I apuntar-ho tot: un diari, un registre
de decisions i un document de problemes. (Capítol 6.)

### 7. Com s'ha treballat — 1:10

**Text (esquema amb fletxes):**
> Jo ho demano → la màquina fa un **pla** → jo el llegeixo i trio →
> escriu el **codi** → **revisions** per capes → jo ho **provo**

**Notes:** el secret no és la màquina, és el mètode. Abans de tocar res
es fa un pla per escrit. Després, altres converses de la mateixa IA
revisen el codi buscant errors expressament. I al final ho provo jo.
Analogia: és com fer d'arquitecta d'una casa sense posar cap maó; no
aixeco la paret, però decideixo on va i comprovo que estigui recta.
(Capítols 8 i 12.)

### 8. Pokedanex — 2:00 (demostració en directe)

**Text:**
> **Pokedanex**
> 22 expansions · 4.393 cartes

**Recorregut de la demostració** (assajar-lo sempre igual):
1. Obrir la web. Expansió 151.
2. Prémer «+» en dues o tres cartes: el comptador puja.
3. Obrir una carta: es veu gran, amb el preu.
4. Ensenyar les estadístiques: què val la col·lecció i què costaria
   completar-la.
5. Passar a la vista d'àlbum.
6. Escriure «pikachu» al cercador: surten també les altres expansions.
7. «Canvia d'expansió» i obrir-ne una altra.

**Notes:** si la web no s'obre, passar a les diapositives R1–R7 i
explicar el mateix sobre les captures.

### 9. Quan la màquina s'equivoca — 1:20

**Text:**
> Completar l'expansió costaria: **0,00 €**
> *L'error perillós és el que sembla correcte.*

**Notes:** tres històries curtes.
- El 0,00 €: la web deia que completar una expansió nova era gratis. El
  càlcul estava «bé» (sumava cartes sense preu), però era fals. Cap
  revisor ho va veure: ho vaig veure jo fent servir la web.
- Dos forats de seguretat que jo no hauria vist mai: els van trobar les
  revisions.
- L'Eevee: vaig demanar dues vegades que fos de tipus «Normal». La
  màquina va dir que no, perquè a les cartes és «Incolor». Tenia raó
  ella. (Capítol 15.)

### 10. El projecte en xifres — 0:40

**Text:**
> **59** sessions de feina · **43** *pull requests* · **25** decisions apuntades
> **30 hores** de web
> **0 €** en serveis · **18 €/mes** l'eina d'IA

**Notes:** tot el que fa servir la web és gratuït. L'única despesa és la
subscripció de l'eina, que amb l'IVA passa una mica dels 20 € que
m'havia posat de límit; dir-ho abans que ho preguntin. (Capítol 22.)

### 11. L'enquesta — 1:00

**Text:**
> **33** persones la van provar sense instruccions
> **8,7** / 10 de nota
> **4,6** / 5 en facilitat d'ús

**Imatge:** el gràfic de la figura 8 del treball, refet amb els colors
de la presentació.

**Notes:** de 9 a 60 anys, 18 col·leccionistes i 15 que no. 30 de 33 hi
posen un 8 o més. Però són gent coneguda, i per això em refio més de les
queixes que de la nota. (Capítol 23.)

### 12. De la queixa al canvi — 1:00

**Text:**
> «No sé com es canvia d'expansió» → un botó que ho diu
> «No entenc què és *reverse holo*» → una frase que ho explica
> «És massa fosca» → tema clar
> «Falten cartes» → de 14 a 22 expansions

**Imatge:** la figura 9 del treball (el mòbil abans i després).

**Notes:** tot es va fer en un cap de setmana, el 21 i 22 de novembre.
Qui va decidir què s'arreglava i què no vaig ser jo. Dir també el que
no s'ha fet: entrar amb un compte. (Capítols 23.4 i 24.)

### 13. Què ha fet la persona — 0:50

**Text:**
> Dir què vull
> Triar
> Provar
> Preguntar a altra gent
> Dir que no

**Notes:** cap d'aquestes cinc coses és programar, però sense elles la
web no estaria bé. Cal saber què es vol i conèixer el tema, que aquí són
les cartes Pokémon. (Capítol 25.)

### 14. Conclusions i límits — 1:10

**Text:**
> ✔ Fa bé el que promet *(amb preus aproximats)*
> ✔ La pot fer servir algú altre *(4,6 / 5)*
> ✔ És a l'abast *(publicada, 18 €/mes)*
>
> **La hipòtesi es confirma, amb una condició: el mètode.**
>
> Queda per saber: d'aquí a uns anys? · una web més gran? · sense ajuda?

**Notes:** amb la màquina tota sola no n'hi ha prou. I dir els límits
abans que els digui el tribunal: és un sol cas, ningú ha llegit el codi
tret de la màquina, i he tingut l'ajuda del meu pare. (Capítols 24 i 26.)

### 15. Tancament — 0:30

**Text:**
> *La màquina ha escrit tot el codi.*
> *Decidir, comprovar i dir que no ho he hagut de fer jo.*
> Gràcies. Preguntes?

**Imatge:** codi QR amb l'adreça de la web.

**Notes:** una frase personal: què pensava al principi (que la IA ho
faria tot sola) i què penso ara.

## Diapositives de reserva per a la demostració

Van al final de tot, després de la 15. Només es fan servir si la web no
s'obre durant la diapositiva 8. Les captures són a
`presentacio/captures/` i es tornen a fer amb
`node tools/captures_presentacio.mjs`.

| # | Captura | Títol | Què s'explica |
|---|---|---|---|
| R1 | `01-inici.jpg` | Així s'obre la web | L'expansió 151, els filtres i les estadístiques |
| R2 | `02-graella.jpg` | Les meves cartes | En color les que tinc, apagades les que em falten; «+» i «−» |
| R3 | `03-carta.jpg` | Una carta de prop | El preu, les còpies que en tinc i què és *reverse holo* |
| R4 | `04-estadistiques.jpg` | Què val la col·lecció | 11,87 € en cartes; completar-la costaria 49,55 € |
| R5 | `05-album.jpg` | Com un àlbum de debò | Les cartes en pàgines, com al carpesà físic |
| R6 | `07b-cerca-altres-expansions.jpg` | Buscar un Pikachu | El cercador troba la carta a totes les expansions |
| R7 | `06-expansions.jpg` | 22 expansions | El panell per canviar d'expansió, amb el progrés de cadascuna |

Captures extres, per si es volen fer servir: `08-tema-clar.jpg` (per a la
diapositiva 12), `09-mobil.jpg` i `10-mobil-carta.jpg` (la web al mòbil) i
`07-cerca.jpg`.

## Coses que encara falten

- El codi QR (cal l'adreça pública de la web).
- El gràfic de l'enquesta amb els colors de la presentació.
- Muntar-ho a Canva i repassar les faltes de totes les diapositives.
- El guió d'un full per portar a l'exposició.
- Assajar amb cronòmetre.
