# Part IV — Resultats i conclusions

> ⚠️ **Nota de treball, per esborrar abans del lliurament.** Esborrany escrit
> el 29 de novembre del 2026. Les xifres del capítol 22 són d'aquell dia. Hi
> ha tres buits marcats amb «PER OMPLIR»: són dades que només té l'autora
> (el cost de la subscripció, com es va repartir l'enquesta i la prova amb
> el telèfon). A més, l'apartat 23.4 no diu qui va decidir quins canvis es
> feien després de l'enquesta: si va ser l'autora, convé dir-ho allà i al
> capítol 25.

---

## 22. Què ha costat

La taula 1 recull les xifres del projecte. Es van comptar el 29 de novembre
del 2026.

| | |
|---|---|
| Dies de feina apuntats al diari | 13, entre el 9 d'agost i el 29 de novembre |
| Sessions de feina | 59 |
| Expansions a la web | 22, amb 4.393 cartes |
| Fitxers de codi | 17 |
| Línies de codi | unes 8.100 |
| Línies de codi escrites a mà per l'autora | 0 |
| Canvis desats (*commits*) | uns 140 |
| *Pull requests* | 43 |
| Entrades a l'històric | 111 |
| Decisions apuntades | 25 |
| Reptes explicats | 20 |
| Persones que han respost l'enquesta | 33 |

*Taula 1. Les xifres del projecte el 29 de novembre del 2026. Font:
elaboració pròpia a partir dels documents del projecte.*

En altres capítols hi ha xifres més baixes. És perquè porten la data del
dia que es van escriure, i la web va créixer molt els últims dies, després
de l'enquesta.

**El temps.** L'autora calcula que ha dedicat unes 30 hores a la web i
unes 40 a aquest treball escrit. És el temps d'explicar què volia, llegir
els plans, provar la web i decidir. El temps que la màquina treballava
sola no hi compta. El diari diu què es va fer cada dia però no quanta
estona, o sigui que aquestes hores són aproximades.

**Els diners.** Els serveis que fa servir la web són gratuïts:
l'allotjament, les dades de les cartes, els preus i el formulari de
l'enquesta. En total, 0 €. L'única cosa que es paga és la subscripció de
l'eina d'intel·ligència artificial. La més barata costa 18 euros al mes
(capítol 21), menys que els 20 euros que s'havien posat de límit.

Aquest projecte no ha tingut una subscripció pròpia. S'ha fet amb la que
paga el pare de l'autora, que també la fa servir per a altres coses. [PER
OMPLIR: quina subscripció és i què costa al mes, i si se sap quina part
n'ha gastat el projecte.] Per això es pot dir què costa l'eina, però no
què hauria costat aquest projecte si l'hagués pagat tot sol.

## 23. Les proves amb usuaris

Per saber si la web serveix a algú altre es va fer una enquesta. Cada
persona obria la web al seu mòbil o al seu ordinador, la provava com
volia i després responia unes preguntes. Ningú no les mirava mentre ho
feien. Per tant, se sap què diu cada persona, però no què va fer
exactament.

### 23.1 Com es va fer

L'autora va fer un formulari de 23 preguntes amb Microsoft Forms, en
català i en castellà. Va estar obert del 15 al 18 de novembre del 2026.
[PER OMPLIR: com es va repartir (WhatsApp, a classe...), a qui, i què
se'ls va dir abans de provar la web. I de qui és el compte del Forms.] El
van respondre **33 persones**: 25 en català i 8 en castellà. No es
demanava el nom.

| | Persones |
|---|---|
| Col·leccionen cartes Pokémon (4 molt sovint i 14 de tant en tant) | 18 |
| No en col·leccionen | 15 |
| Van provar la web només amb el mòbil | 21 |
| Només amb l'ordinador | 9 |
| Amb tots dos | 3 |

*Taula 2. Qui va respondre l'enquesta. Tenen entre 9 i 60 anys. Font:
elaboració pròpia a partir de l'enquesta.*

### 23.2 Què en pensen

| Pregunta | Mitjana | Nota més baixa | Nota més alta |
|---|---|---|---|
| Nota global (d'1 a 10) | 8,7 | 5 | 10 |
| És fàcil de fer servir sense instruccions (d'1 a 5) | 4,6 | 3 | 5 |
| Disseny (d'1 a 5) | 4,4 | 2 | 5 |
| Filtres (d'1 a 5) | 4,4 | 3 | 5 |
| Confiança per guardar-hi la col·lecció (d'1 a 5) | 4,2 | 1 | 5 |

*Taula 3. Les notes de l'enquesta. Font: elaboració pròpia a partir de
l'enquesta (33 respostes, del 15 al 18 de novembre del 2026).*

Les notes són altes. 30 de les 33 persones li posen un 8 o més, i 29 diuen
que han entès de seguida per a què serveix. Ningú no ha perdut les cartes
que havia marcat. 22 la recomanarien, 11 diuen que potser i cap diu que
no.

També se'ls preguntava si la web els havia estat útil. 23 diuen que sí, 6
que una mica i 4 que no o no gaire. Tres d'aquests quatre no col·leccionen
cartes. Una ho explica així: «He marcat que no m'ha resultat gaire útil
perquè no col·lecciono Pokémon, però segur que ho és per a qui ho faci.»

### 23.3 On s'encallen

El més interessant són les respostes escrites. Hi surten quatre problemes
que es repeteixen.

- **El clic sobre una carta.** La web tenia un control que es deia
  «Marcar». Segons com estava posat, clicar una carta l'obria o n'afegia
  una còpia. Tres persones que no es coneixen es van queixar del mateix.
  Una va escriure: «Esperava que al clicar sobre una carta es veiés en gran
  sempre.»
- **Canviar d'expansió.** S'havia de clicar el logotip de dalt, i tres
  persones no ho van trobar. Una diu: «Al principi pensava que tota la web
  era només per a Shrouded Fable.»
- **Les paraules de les cartes.** 10 persones no van entendre què és una
  carta *reverse holo*. Dels que no col·leccionen cartes són 8 de 15. Dels
  que en col·leccionen, només 2 de 18.
- **El mòbil.** 16 persones del formulari català van fer servir només el
  mòbil, i 6 diuen que la web no es veia bé. El formulari no preguntava
  què es veia malament.

El número del mòbil és només del formulari català. Al castellà, aquesta
pregunta estava mal escrita, perquè en feia dues alhora («Es veu bé? Hi ha
textos tallats?»). Si algú responia «no», no se sap a quina de les dues
contestava. Per això aquelles vuit respostes no s'han comptat.

### 23.4 Què s'ha canviat arran de l'enquesta

Després de llegir les respostes es va decidir què s'arreglava. Els dos
canvis més grans van ser treure el control «Marcar» i afegir un tema clar.
Tot es va fer entre el 21 i el 22 de novembre. Hi van treballar diverses
converses alhora (capítol 10) i una altra que les coordinava.

| Què deien | Persones | Què s'ha fet |
|---|---|---|
| El clic fa coses diferents segons «Marcar» | 3 | S'ha tret «Marcar». Ara clicar una carta sempre l'obre |
| No es veu com es canvia d'expansió | 3 | Ara és un botó que diu «Canvia d'expansió» |
| No entenen què és *reverse holo* | 10 | Una frase que ho explica quan s'obre la carta |
| No trobo una carta si no sé de quina expansió és | 2 | El cercador busca a totes les expansions, encara que s'escrigui amb faltes |
| Falten cartes, com les de l'expansió 151 | 2 | Vuit expansions més: de 14 a 22 |
| D'on surten els preus? | 1 | Ara es veu d'on surten i de quin dia són |
| És massa fosca; vull un tema clar | 2 | Les cartes que falten es veuen més clares, i hi ha tema clar |
| No es veu bé al mòbil | 6 | Es veuen cartes només d'obrir la web i els botons són més grans |
| Entrar amb un compte | 2 | No s'ha fet (capítol 24) |

*Taula 4. El que es va demanar a l'enquesta i el que s'ha fet. Font:
elaboració pròpia a partir de l'enquesta i de l'històric del projecte.*

| Abans de l'enquesta | Després |
|---|---|
| ![La web al mòbil abans de l'enquesta](figures/fig-mobil-graella-abans.jpg) | ![La web al mòbil després dels canvis](figures/fig-mobil-graella.jpg) |

*Figura 8. La web en un mòbil, abans i després dels canvis. Abans s'havia
de baixar força per veure la primera carta. Les captures estan fetes amb
una pantalla simulada de 390 píxels d'amplada. Font: elaboració pròpia.*

Cal dir una cosa important. Les notes de l'enquesta són de la web d'abans
dels canvis. Ningú de fora no ha tornat a provar la d'ara, i per tant no
se sap si els problemes han quedat arreglats. A més, els canvis del mòbil
només s'han provat amb una pantalla simulada. [PER OMPLIR: si l'autora fa
la prova amb un telèfon de debò abans d'entregar, dir aquí quin telèfon i
què ha vist.]

Les preguntes, totes les taules i totes les respostes escrites són a
l'annex 1.

## 24. Els límits

Aquest treball té límits, i s'han de dir.

**És un sol cas.** Hi ha una persona, una eina i una web. Amb això no es
pot dir que qualsevol persona pugui fer qualsevol web. A més, l'autora no
ho ha fet tota sola: el seu pare li ha explicat com funcionen aquestes
eines i ha provat la web, com diuen els agraïments.

**Ningú ha llegit el codi, tret de la màquina.** L'autora no el sap
llegir. Tots els revisors són la mateixa màquina que el va escriure
(capítol 12), i no hi ha proves automàtiques (capítol 14). La revisió va
trobar dos forats de seguretat, però no es pot saber si n'hi ha més.

**L'enquesta s'ha passat a gent coneguda.** Són persones properes a
l'autora, i és fàcil que hagin posat una nota més alta. Per això les
queixes concretes són més de fiar que el 8,7. I la web d'ara encara no
l'ha provat ningú de fora.

**La web depèn d'altres.** Les dades i els preus venen de dos serveis
gratuïts, que poden fallar o tancar. Un d'ells va fallar moltes vegades el
dia que es van afegir les expansions noves. I el codi l'escriu una eina de
pagament. Si un dia puja de preu o desapareix, l'autora no podria
continuar la web, perquè no entén el codi.

**Hi ha coses que s'han demanat i no s'han fet.** A l'enquesta es
demanava entrar amb un compte, poder instal·lar la web al mòbil com una
aplicació, tenir una llista de les cartes que es busquen, intercanviar
cartes i afegir-hi altres jocs. La més important és la primera. Ara la
col·lecció es queda en un sol aparell, i una persona va posar un 1 a la
confiança justament per això.

## 25. Què ha fet realment la persona

Si l'autora no ha escrit ni una línia de codi, què ha fet? Hi ha cinc
coses que es veuen clares al projecte.

**Dir què volia.** Abans de començar es va fer una entrevista per decidir
què havia de fer la web i què no (capítol 7). La màquina feia les
preguntes i l'autora les contestava.

**Triar.** Moltes vegades hi havia diverses maneres de fer una cosa. La
màquina les proposava i se'n triava una. Per als dissenys, per exemple,
es demanaven tres propostes per escrit (capítol 8). El projecte té 25
decisions apuntades, amb les opcions que es van descartar.

**Provar la web.** Dos dels errors més importants no els va trobar cap
revisor. Els va trobar l'autora fent servir la web (capítol 15). Quan la
web deia que completar una col·lecció costava 0,00 €, no sortia cap avís
d'error. Calia algú que sabés que això no pot ser.

**Preguntar a altra gent.** L'enquesta la va fer l'autora. Va servir per
veure coses que ni ella ni la màquina havien vist. Per a qui ha fet la
web, tot sembla fàcil d'entendre. Per a qui hi entra per primer cop, no
sempre ho és.

**Dir que no.** No es van acceptar totes les propostes de la màquina. I
un cop va ser la màquina la que no va fer cas a l'autora, i tenia raó:
era el tipus de l'Eevee (capítol 15).

Cap d'aquestes coses és programar. Però per fer-les cal saber què es vol
i conèixer el tema, que aquí són les cartes Pokémon. La persona no escriu
el codi, però és la responsable que la web estigui bé.

## 26. Conclusions

La hipòtesi era que una persona que no sap programar pot crear una pàgina
web útil si tot el codi l'escriu una intel·ligència artificial. A la
introducció es deia que la web seria útil si complia tres condicions.

**Fa bé el que promet.** Sí, però amb un dubte. Els càlculs es van
repassar a part i estaven bé (capítol 14). Però els preus són aproximats,
i dues vegades la web va ensenyar números que semblaven bons i no ho eren
(capítol 19). Es van arreglar. No es pot assegurar que no en quedi algun.

**La pot fer servir algú altre.** Sí. 33 persones que no havien
participat en el projecte la van fer servir sense que ningú els expliqués
com. A la facilitat d'ús li van posar un 4,6 sobre 5. El que costava més
d'entendre eren les paraules de les cartes, sobretot per als que no en
col·leccionen.

**És a l'abast.** Sí, amb una cosa pendent. La web és publicada, els
serveis són gratuïts i l'eina més barata costa 18 euros al mes. A
l'ordinador funciona bé. Al mòbil, alguns no la veien bé, i els canvis que
s'hi han fet encara no s'han provat en un telèfon de debò.

Per tant, la hipòtesi **es confirma**, però s'hi han d'afegir dues coses.

La primera és que no saber programar no vol dir no fer res. A la Part I
es deia que el codi que fa una intel·ligència artificial sol funcionar,
però moltes vegades no és segur. En aquest projecte ha passat això mateix.
La web va funcionar des del primer dia, i tot i així la revisió hi va
trobar dos forats de seguretat i un tros de codi que no servia per a res.
Amb la màquina tota sola no n'hi ha prou. Han calgut les regles, els
plans, les revisions i, al final, preguntar a la gent que la fa servir.

La segona és que la persona continua tenint feina, encara que sigui una
altra. Ha de saber què vol, explicar-ho bé, provar la web i fer cas del
que li diuen els usuaris.

Queden tres dubtes que aquest treball no pot respondre.

- **Què passarà amb la web d'aquí a uns anys.** L'autora té una web de
  més de 8.000 línies de codi que no sap llegir. Ara la pot canviar perquè
  té l'eina. Més endavant, no se sap.
- **Si serviria per a una web més gran.** Pokedanex és petita i no guarda
  dades de ningú. En una web amb comptes i dades privades, un error de
  seguretat seria molt més greu.
- **Si es pot fer sense ajuda.** L'autora ha tingut a prop algú que entén
  aquestes eines. No se sap si una persona tota sola hauria arribat al
  mateix lloc.

Abans de començar, l'autora pensava que la màquina ho faria gairebé tot
sola i sense errors. No ha estat així. La màquina ha escrit tot el codi,
però qui ha hagut de comprovar que la web estigués bé ha estat la
persona.
