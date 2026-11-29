# Preliminars i introducció

> ⚠️ **Nota de treball, per esborrar abans del lliurament.** Aquest document
> conté les parts que van davant del cos del treball: portada, abstract,
> índex, presentació i introducció. Al final hi ha el pressupost de pàgines
> de tot el treball, que no s'entrega.

---

## Portada

**Títol:** *Vibe coding*: fer una web sense saber programar

**Subtítol:** Un experiment de programació per intenció

**Autora:** Edanna Reves Blanco

**Grup classe:** 2n de batxillerat A

**Tutora:** Rosa Martínez

**Centre:** Maristes Anna Ravell

**Data:** 30 de novembre del 2026

---

## Abstract

> Les orientacions demanen unes 250 paraules en una llengua estrangera.

Can someone who cannot program build a useful website? This research project
tests that question with a real experiment. The author, a secondary school
student with no programming knowledge, built Pokedanex, a website for
Pokémon card collectors: users mark the cards they own and the site
estimates the value of their collection and the cost of completing it. One
rule was fixed from the start: the author would not write a single line of
code. All of it had to be produced by an artificial intelligence coding
agent, following instructions given in plain language. This way of working
became known in 2025 as *vibe coding*.

The first part reviews published studies, which suggest that code generated
by artificial intelligence usually works but is often insecure. The second
part describes the method used to deal with that risk: written rules, plans
written before each change and several layers of review. The third part describes the resulting
website, which has more than 8,000 lines of code, none of them typed by the
author, and is published online.

In November 2026, 33 people who had not taken part in the project tried the
website and answered a questionnaire. They rated it 8.7 out of 10 and its
ease of use 4.6 out of 5, and their criticisms led to a last round of
changes. The hypothesis is confirmed, with one condition: the result can be
trusted because of the method, not because of the machine alone.

The person still has to decide what is wanted, check the result and say no
when it is wrong.

---

## Índex

> L'índex definitiu el genera el processador de textos a partir dels títols,
> amb els números de pàgina. Aquest és l'esquema que ha de sortir.

**Presentació**

**Introducció**

**Part I — Marc teòric: què és la programació per intenció**

1. Del codi a la intenció: què és el *vibe coding*
2. Com funciona la màquina que escriu el codi
3. L'agent: què pot fer i què recorda
4. El panorama d'eines
5. Què diu la recerca sobre si això funciona

**Part II — Metodologia: com s'ha treballat**

6. Les regles del joc
7. Dir-ho bé: com es demana una cosa a la màquina
8. Pensar abans de fer: els plans
9. Quan la feina es repeteix: les receptes guardades
10. Repartir la feina: agents i subagents
11. Dues converses alhora
12. La revisió per capes
13. Guardar-ho tot: l'historial de canvis
14. Com es comprova que funciona
15. Quan la màquina s'equivoca

**Part III — El producte: la web Pokedanex**

16. Què havia de fer
17. Com està feta per dins
18. Les funcionalitats, una per una
19. D'on surten les dades i els preus
20. Ordinador i mòbil
21. Publicar-la a internet

**Part IV — Resultats i conclusions**

22. Què ha costat
23. Les proves amb usuaris
24. Els límits
25. Què ha fet realment la persona
26. Conclusions

**Glossari**

**Fonts d'informació**

**Annexos**

---

## Presentació

Em dic Edanna Reves Blanco, tinc 16 anys i soc alumna de 2n de batxillerat
de Maristes Anna Ravell. Aquest és el meu treball de recerca, que he fet amb
la tutoria de Rosa Martínez. El vaig començar el març del 2026, quan feia
1r, amb Josep Carbonell de tutor fins al final d'aquell curs.

El treball parteix d'una pregunta que es pot dir en una línia: **es pot crear
una pàgina web útil sense saber programar?** Per respondre-la no n'hi havia
prou de llegir què en diuen els altres. Calia provar-ho. Per això el treball
té dues meitats que van juntes: una pàgina web de debò, que es diu Pokedanex i
serveix per portar el compte d'una col·lecció de cartes Pokémon, i aquest
document, que explica com s'ha fet i què se n'ha après.

### Per què aquest tema

Sempre m'ha interessat el món de la tecnologia, sobretot la intel·ligència
artificial. Quan vaig saber què era el *vibe coding*, vaig voler provar de
fer una pàgina web d'aquesta manera.

Vaig triar una web de cartes Pokémon perquè m'interessa el col·leccionisme
i és una eina que em resulta útil a mi mateixa. Crec que també pot ajudar
altres col·leccionistes.

Abans de començar pensava que tot seria més autònom i que la
intel·ligència artificial no faria gairebé cap error. No ha estat així, i
això ha canviat la pregunta del treball. Al principi em preguntava només si
es podia fer una web sense programar. En veure que la màquina tota sola no
en tenia prou, la pregunta important va passar a ser si la web que en
sortia era útil.

### Com s'ha fet

Abans de començar em vaig posar una norma: **jo no escric ni una línia de
codi**. Tot el codi de la web l'ha escrit una eina
d'intel·ligència artificial a partir del que jo li demanava amb paraules
normals. Si hagués corregit a mà encara que fos una coma, la pregunta del
treball hauria quedat sense resposta, perquè ja no se sabria què hauria fet
la màquina i què hauria fet jo.

La segona norma era el pressupost: com a màxim 20 euros al mes. La
tercera, apuntar-ho tot. Des del primer dia de feina amb la web, el 9
d'agost del 2026, les sessions de feina han quedat escrites en un diari,
les decisions en un registre de decisions i els problemes més difícils
en un document a part. Aquests documents són la font principal de la
part pràctica del treball, i van als annexos.

### Les dificultats

N'hi ha hagut unes quantes, i el treball en dedica un capítol sencer, el
15. N'avanço dues, perquè són de dues maneres diferents.

La primera va ser tècnica. La web treu les dades de les cartes d'un servei
d'internet gratuït, i aquest servei fallava quan volia: de vegades responia i
de vegades no. La solució va ser deixar de dependre'n a cada visita i guardar
una còpia de les dades dins del mateix projecte.

La segona va ser de confiança. La màquina escriu un codi que té molt bon
aspecte, i això no vol dir que sigui correcte. Un dia es va descobrir que una
funció que semblava acabada no es podia activar de cap manera. Un altre dia
van aparèixer dos forats de seguretat que jo no hauria vist mai. Cap d'aquests
errors es va trobar mirant la web: es van trobar perquè hi havia revisions
fetes expressament per buscar-los.

### Agraïments

Vull donar les gràcies, sobretot, al meu pare. Sense ell aquest treball no
hauria estat possible.

Ell paga la subscripció de Claude perquè jo la pugui fer servir, i el
projecte es desa al seu compte de GitHub. Li n'estic molt agraïda.

També m'ha ajudat a entendre els conceptes fonamentals de la
intel·ligència artificial i dels agents, que són la base d'aquest treball.
I m'ha ajudat a revisar la web: l'ha provat i m'ha donat consells.

Gràcies per haver-me acompanyat durant tot el camí.

---

## Introducció

### La pregunta

Fins fa molt poc, qui volia una pàgina web a mida només tenia dos camins:
aprendre a programar, que demana anys, o pagar algú que en sabés. El 2 de
febrer del 2025 l'informàtic Andrej Karpathy va posar nom a un tercer camí en
un missatge a la xarxa social X: descriure amb paraules el que es vol i
deixar que una intel·ligència artificial escrigui el codi. En va dir *vibe
coding*. El novembre del mateix any, el diccionari Collins ja l'havia triat
paraula de l'any (Collins Dictionary, 2025). En català, el TERMCAT ha fixat
el terme **programació per intenció** (TERMCAT, 2026). El capítol 1 explica
aquesta història amb detall.

Aquest treball vol comprovar si aquest tercer camí existeix de debò. La
hipòtesi és la següent:

> **Una persona que no sap programar pot crear una pàgina web útil si tot el
> codi l'escriu una intel·ligència artificial.**

### Per què no és evident

Hi ha motius per creure que sí. El mateix Departament d'Educació explica als
mestres que aquestes eines permeten «crear aplicacions educatives sense tenir
coneixements de programació» (Departament d'Educació, 2025).

Però també hi ha motius per dubtar-ne, i són seriosos. Una empresa de
seguretat va posar a prova més de cent models d'intel·ligència artificial i
va trobar que prop del 45 % del codi que generaven tenia algun forat de
seguretat (segons la nota de premsa de Veracode, 2025). I en un
experiment amb setze programadors experimentats, les feines que feien amb
l'eina els portaven un 19 % més de temps que les que feien sense, tot i que
ells es pensaven que els feia anar més de pressa (METR, 2025).

És a dir: la màquina escriu codi que funciona, però no sempre és de fiar,
i qui la fa servir no sempre s'adona del que passa. Si això els passa als
professionals, què li passarà a algú que ni tan sols sap llegir el codi?
Per això val la pena comprovar la hipòtesi: no se sap quina serà la
resposta.

### Què vol dir «útil»

La hipòtesi parla d'una web *útil*, i aquesta paraula s'ha de definir abans
de començar. Si no, qualsevol resultat es podria donar per bo. En aquest
treball, la web es considera útil si compleix tres condicions:

1. **Fa bé el que promet.** Calcula correctament el valor de la col·lecció i
   el que costaria completar-la.
2. **La pot fer servir algú altre.** Una persona que no ha participat en el
   projecte la pot utilitzar sense que ningú li expliqui com.
3. **És a l'abast.** Està publicada a internet, funciona en un ordinador i en
   un mòbil, i mantenir-la no costa més de 20 euros al mes.

### Els objectius

De la hipòtesi en surten cinc objectius concrets:

- **Construir** una web real i publicar-la sense que l'autora escrigui cap
  línia de codi.
- **Documentar** tot el procés mentre passa: què es demana, què es decideix,
  què falla i què costa.
- **Comprovar** si el resultat és útil, amb les tres condicions de l'apartat
  anterior.
- **Donar a conèixer** la programació per intenció (*vibe coding*): què
  és, com funciona i quins límits té.
- **Esbrinar** què ha de fer la persona quan el codi l'escriu una màquina.

L'últim objectiu és potser el més interessant. Si la resposta a la
hipòtesi és que sí, de seguida surt una altra pregunta: si no has escrit
el codi, què has fet tu?

### Com s'ha investigat

El treball va començar el 24 de març del 2026, amb la tria del tema i de la
hipòtesi. La web es va començar a construir el 9 d'agost del 2026.

El mètode és un experiment amb un sol cas: un projecte, una persona i una
eina. Això té un avantatge i un límit.

L'avantatge és que tot està registrat. Les afirmacions de la part pràctica no
surten de la memòria de l'autora, sinó de documents escrits mentre es feia la
feina.

El límit és que un sol cas no demostra una regla general. A més, aquestes
eines no responen mai dues vegades igual, com explica el capítol 2. Qui
repetís el projecte amb les mateixes instruccions obtindria una web semblant,
no la mateixa. Per això el treball descriu el mètode amb tant de detall: el
resultat no es pot repetir, però la manera de treballar sí.

### Com està organitzat aquest document

El treball té quatre parts, i cadascuna va en aquest ordre per un motiu.

La **Part I** recull el que ja se sabia abans de començar: què és la
programació per intenció, com funcionen les eines i què diuen els estudis.
Va primer perquè d'aquí surt una predicció: si els estudis tenen raó, un
projecte fet sense vigilar el codi hauria d'acabar amb errors greus.

La **Part II** explica com s'ha treballat per evitar-ho. Cada capítol parteix
d'un problema que va aparèixer durant el projecte i de la manera com es va
resoldre. Va abans que el producte perquè una web feta així no es pot jutjar
sense saber com s'ha fet.

La **Part III** descriu el que n'ha sortit: què fa la web, com està feta i
d'on treu les dades.

La **Part IV** torna a la pregunta del principi. Hi ha el que ha costat el
projecte, les proves amb usuaris, els límits que s'han trobat i les
conclusions.

Al final hi ha un glossari amb els termes tècnics, les fonts d'informació i
els annexos amb els documents del projecte.

---

## Pressupost de pàgines (eina de treball, no s'entrega)

Les orientacions demanen un mínim de 20 pàgines i el treball s'ha plantejat
entre 40 i 50. El càlcul es fa amb el format que demanen les orientacions
(lletra d'11 o 12 punts i interlineat d'1,5). Amb lletra de 12 hi caben unes
375 paraules per pàgina de text seguit; és una estimació, i s'haurà de
comprovar quan el text es passi al processador de textos.

| Part | Pàgines | Paraules aproximades | Estat |
|---|---|---|---|
| Portada | 1 | — | Feta |
| Abstract | 1 | 250 | Esborrany |
| Índex | 2 | — | Es genera al final |
| Presentació | 2 | 650 | Esborrany |
| Introducció | 3 | 1.000 | Esborrany |
| Part I — Marc teòric (5 capítols) | 10 | 3.700 | Esborrany revisat (3.600 paraules) |
| Part II — Metodologia (10 capítols) | 11 | 3.700 | Esborrany (3.200 paraules) |
| Part III — El producte (6 capítols) | 8 | 2.200 | Esborrany (2.500 paraules) |
| Part IV — Resultats i conclusions (5 capítols) | 6 | 2.000 | Esborrany (2.100 paraules) |
| Glossari | 1,5 | 550 | Esborrany |
| Fonts d'informació | 2 | — | Recollides a `fonts.md` |
| **Total** | **47,5** | | |

Tres coses que s'han de tenir presents:

- **Queden dues pàgines i mitja de marge** fins a les 50. Són per a les taules i les
  figures que encara no s'han comptat.
- **La Part III té menys paraules per pàgina** perquè hi van les captures de
  pantalla de la web.
- **Els annexos no entren en el còmput.** Hi van el diari, l'històric, les
  decisions i el detall tècnic.

La Part II és la que va més justa: deu capítols en onze pàgines vol dir una
pàgina per capítol. Si en fa falta més, s'ha de treure de la Part III i no de
la Part IV, perquè les conclusions són un criteri sencer de la rúbrica.
