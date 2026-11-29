# Diari de desenvolupament

Registre de cada sessió de treball: què s'ha fet, eines usades, costos i
problemes. Aquest document és font primària per a la part pràctica del
treball escrit.

---

## 2026-08-09 — Inici del projecte

**Què s'ha fet:**
- Creat el repositori a GitHub (`GerardRevesV/pokedanex`) i clonat en local.
- Definida l'estructura de carpetes del projecte (`app/`, `docs/`,
  `treball/`, `presentacio/`).
- Creada la planificació per fases (`docs/planificacio.md`).
- Creades les regles del projecte (`CLAUDE.md`): no escriure codi a mà,
  pressupost màxim 20 €/mes, documentar-ho tot.
- Iniciada la Fase 0: entrevista d'especificacions.

**Eines usades:** GitHub (gratuït), Claude Code (assistent d'IA).

**Costos:** 0 € (de moment només eines gratuïtes; el cost de l'assistent
d'IA es documentarà quan es concreti la subscripció usada).

**Problemes:** cap.

## 2026-08-09 — Fase 1: script de dades i esquelet de la web

**Què s'ha fet:**
- Tancada la Fase 0 (especificacions versió 2, amb calendari) i preses les
  decisions de fonaments: web estàtica sense frameworks, dades de
  pokemontcg.io amb memòria cau local versionada i preus de Cardmarket amb
  data visible.
- Creat l'script `tools/fetch_data.py`, que descarrega el set Shrouded
  Fable i en guarda una versió nova datada a `app/data/versions/`. Generada
  la primera versió de dades (2026-08-09, 99 cartes).
- Creat l'esquelet de la web a `app/`: graella de cartes amb cercador,
  selector de versions de dades, botó "Actualitza dades" (crea versions
  noves desades al navegador, sense sobreescriure mai res) i interfície en
  tres idiomes (català, castellà i anglès).

**Eines usades:** Claude Code (assistent d'IA), Python (només llibreria
estàndard), API gratuïta de pokemontcg.io, servidor local de proves
(`python -m http.server`).

**Costos:** 0 €.

**Problemes:**
- L'API de pokemontcg.io retornava un error 403: bloqueja el User-Agent
  per defecte de Python. Resolt enviant-ne un de propi ("Pokedanex/1.0").
- L'API falla de tant en tant amb errors de servidor (5xx). Resolt amb
  reintents automàtics amb esperes creixents, tant a l'script com a la web.

## 2026-08-09 — Doble revisió, verificació al navegador i flux de PR

**Què s'ha fet:**
- Doble revisió de l'esquelet: validadors del workflow (7 problemes trobats
  i arreglats) + revisor independent (confirma els arranjaments, cap error
  crític nou, clau de l'API neta a tot el repositori i historial).
- Verificació de la web al navegador real: zero errors de consola, canvi
  d'idioma en calent, cercador i cartes secretes correctes, botó
  "Actualitza dades" funcionant de punta a punta.
- Creat el document d'arquitectura (`docs/arquitectura.md`).
- Tancada la Fase 1 i adoptat el flux de branques + pull requests (D-005),
  amb un primer pull request de prova.

**Eines usades:** Claude Code (orquestrador + subagents de validació i
arreglat), navegador integrat, git i GitHub.

**Costos:** 0 €.

**Problemes:** cap de nou; queda apuntat que els preus de Cardmarket dins
l'API poden anar endarrerits (s'estudiarà CardTrader a la Fase 2).

## 2026-08-09 — Fase 2: col·lecció, àlbum i estadístiques

**Què s'ha fet:**
- Construït el cor de la web amb l'equip d'agents en 4 blocs: estat de la
  col·lecció (comptadors per variant normal/reverse/holo, exportar/importar/
  buidar), marcatge a la graella (+/− d'un clic, cartes apagades, filtres),
  vista d'àlbum de carpesà (dues pàgines 3×3 amb navegació) i panell
  d'estadístiques (valor, cost de completar i objectiu triable).
- En paral·lel, recerca de l'API de CardTrader: viable i gratuïta però
  posposada (docs/recerca-cardtrader.md).
- Doble revisió: 6 problemes trobats i arreglats (2 de seguretat subtils a
  la importació de JSON) + revisor independent amb veredicte net.
- Verificació funcional al navegador i pull request de la Fase 2.

**Eines usades:** Claude Code (orquestrador + 8 agents del workflow + 1
revisor independent), navegador integrat, git i GitHub.

**Costos:** 0 €.

**Problemes:** cap de nou. Detall interessant per al treball: els
validadors van caçar dos forats de seguretat subtils (ids "__proto__" a la
importació) que un sol revisor hauria pogut passar per alt — la revisió en
capes funciona.

## 2026-08-10 — Fase 2.1: polits i marcatge amb clics

**Què s'ha fet:**
- Tapats els tres forats de les especificacions: zoom d'imatge gran,
  filtres desplegables (raresa/tipus/categoria) i pastilles de color dels
  tipus d'energia. Cada tasca amb el seu pla propi i executor.
- Coses menors: data.js unificat amb storage.js i decisió D-006 ampliada
  dient el comportament real (comprovat al codi abans d'escriure-ho).
- Funcionalitat nova demanada per l'Edanna: marcatge ràpid amb clic
  esquerre (+1) i clic dret (−1) a graella i àlbum, amb menú de variant
  activa (Consulta/Normal/Reverse/Holo).
- Dues rondes de revisió amb subagents a cada bloc (auditoria
  d'especificacions/UX + revisió de codi + arreglador independent), més
  revisor final d'ulls frescos i verificació funcional al navegador.
  Detalls de qualitat caçats pels revisors: contrast WCAG de les
  pastilles, atrapament del focus del zoom, curses del flaix visual.

**Eines usades:** Claude Code (orquestrador + 10 agents del workflow de
polits + 5 del de marcatge + revisor independent), navegador integrat,
git i GitHub.

**Costos:** 0 €.

**Problemes:** cap de greu. El panell del navegador integrat no permetia
fer captures (pestanya no visible); la verificació es va fer igualment
per DOM amb JavaScript.

## 2026-08-10 — Inici de la Fase 3: publicació a GitHub Pages

**Què s'ha fet:**
- Fet públic el repositori de GitHub (decisió D-007), després de verificar
  que a l'historial de git no hi ha cap secret (el `config.json` amb la
  clau de l'API no s'ha comitejat mai).
- Creat el flux de publicació automàtica amb GitHub Actions
  (`.github/workflows/pages.yml`, pull request #3): publica la carpeta
  `app/` a GitHub Pages a cada canvi de `main`.
- Verificada la web publicada en viu a
  https://gerardrevesv.github.io/pokedanex/: les 99 cartes carreguen amb
  preus, marcar cartes funciona i actualitza les estadístiques, zero
  errors de consola i cap desbordament horitzontal en pantalla de mòbil
  (375 px).

**Eines usades:** Claude Code (assistent d'IA), GitHub Actions i GitHub
Pages (gratuïts), navegador integrat per a la verificació.

**Costos:** 0 €. Sessió curta.

**Problemes:** cap.

## 2026-08-10 — Fase 2.2: preu a cada fitxa i ordenació de la graella

**Què s'ha fet:**
- Preu orientatiu de Cardmarket a cada fitxa de la graella (variant normal
  o la primera amb preu conegut), amb format de moneda segons l'idioma i
  guió explicatiu quan no hi ha preu.
- Selector d'ordenació de la graella: número de col·lecció (defecte),
  preu descendent, il·lustrador i número de Pokédex. L'àlbum no canvia
  mai d'ordre: representa el carpesà físic.
- Micro-correccions: contrast WCAG AA de les pastilles «darkness» i
  neutra, i neteja de l'estat de càrrega del zoom en tancar-lo.
- Ronda d'arreglador: desactivada l'opció d'il·lustrador quan les dades
  no porten el camp, i escrita la documentació de la sessió.
- La fitxa-zoom marcable (petició de l'Edanna): el zoom s'obre també des
  de l'àlbum i porta els comptadors − / + de totes les variants a dins,
  més el botó «Veure a la graella». Els revisors van caçar codi mort (el
  marcatge amb clic sobre la imatge gran era inabastable) i es va retirar.

**Eines usades:** Claude Code (agents constructors + arreglador
independent), servidor local de Python per provar, git.

**Costos:** 0 €.

**Problemes:** cap carta de la versió de dades 2026-08-09 porta el camp
`artist`, així que «Ordena per il·lustrador» no tenia cap efecte visible;
s'ha desactivat l'opció fins que una versió futura porti el camp. A més,
la branca anava un commit per darrere de `main` i el diff semblava
esborrar una entrada de l'històric: s'ha portat la versió de `main` del
fitxer a la branca i el diff ha quedat net.

## 2026-08-11 — Fase 2.2: mode Catàleg (visualització a tot color)

**Què s'ha fet:**
- Funcionalitat demanada per l'Edanna: commutador Col·lecció / Catàleg al
  costat del de Vista. En mode Catàleg totes les cartes es veuen a tot
  color (graella i àlbum) i les tingudes es distingeixen amb un marc
  daurat fi; la tria es recorda al navegador
  (`pokedanex.displayMode`).
- Es van fer tres propostes de disseny del marc i un jutge-planificador
  va triar la "Vora Daurada de Mestre" (or = llenguatge propi de
  "tinguda"; el turquesa ja vol dir interacció) amb el hover pla d'una
  altra proposta. Una de les propostes descartades tenia CSS invàlid.
- Implementació mínima: atribut `data-visualitzacio` al body (mateix
  patró que el mode de marcatge), CSS nou amb `:where()` per no barallar
  especificitats amb el flaix de marcar i el ressaltat, tres claus i18n
  noves i cap canvi a album.js, collection.js ni markmode.js.

**Eines usades:** Claude Code (planificador + executor), servidor local
de Python i navegador integrat per verificar, git.

**Costos:** 0 €.

**Problemes:** el pla proposava per a les fundes de l'àlbum una capa de
fons translúcida sota el marc daurat, però amb transparència l'or es
veuria per tota la funda; s'ha substituït per l'equivalent opac del
mateix color.

## 2026-08-11 — Fase 2.2: zoom universal amb Ctrl+clic

**Què s'ha fet:**
- Petició de l'Edanna: Ctrl+clic (Cmd al Mac) sobre una carta obre el
  zoom en qualsevol mode de marcatge, a la graella i a l'àlbum, sense
  marcar cap còpia. Arregla la limitació documentada que en mode variant
  no es podia fer zoom. El mode Consulta no canvia gens.
- Descobribilitat: en mode de marcatge, cada carta porta un rètol
  emergent ("Ctrl+clic: veure la carta") amb clau i18n als tres idiomes;
  el rètol es posa i es treu en canviar de mode sense repintar la graella.

**Eines usades:** Claude Code (planificador + executor), servidor local
de Python per verificar, git.

**Costos:** 0 €.

**Problemes:** dos de bons, caçats pels auditors i arreglats després:
(1) Ctrl+clic sobre un botó +/− marcava en lloc d'obrir el zoom (els
botons aturen la propagació del clic); s'ha resolt passant la carta
sencera als botons, i ara Ctrl+clic hi obre el zoom com a la resta de
la carta. (2) A macOS, Ctrl+clic no genera un clic sinó el
esdeveniment de menú contextual: sense arreglar-ho, un usuari de Mac
que seguís el rètol hauria RESTAT una còpia en lloc de fer zoom; els
gestors de clic dret ara detecten el Ctrl i obren el zoom també al Mac.

## 2026-08-11 — Expansió nova: Prismatic Evolutions (estrena de la skill)

**Què s'ha fet:**
- Afegida l'expansió **Prismatic Evolutions** (`sv8pt5`, 180 cartes)
  seguint per primera vegada la skill `afegir-expansio` pas a pas:
  identificació del set a l'API, baixada i registre amb
  `tools/fetch_data.py`, tema visual nou a `temes.js` i verificació
  completa al navegador (selector, recompte 180/180, canvi de tema
  d'anada i tornada, zero errors de consola).
- Tema del set: **daurat prismàtic** `#f0a830` (color dominant de les
  gemmes del logotip, extret amb un petit script de Python), text
  `#241600` sobre l'accent. Contrastos WCAG AA calculats: 9,32:1 /
  8,60:1 / 8,34:1 sobre els tres fons i 8,70:1 el text sobre l'accent
  (mínim exigit: 4,5:1).

**Eines usades:** Claude Code amb la skill `afegir-expansio`, API
pokemontcg.io, servidor local de Python i navegador integrat, git.

**Costos:** 0 €.

**Problemes:** l'API ha estat inestable com sempre (errors 500 a la
cerca del set i un reintent durant la baixada), però els reintents ja
previstos ho han absorbit tot.

## 2026-08-11 — Botonet d'ordre al selector d'expansions

**Què s'ha fet:**
- Afegit un botonet (↑/↓) al costat de la cerca del panell del Compendi
  per invertir l'ordre de la llista d'expansions per data de sortida
  (del més antic al més nou per defecte, invertible amb un clic).
- La tria es desa al navegador (`pokedanex.ordreExpansions`) i el rètol
  del botó, traduït als tres idiomes, explica l'ordre actual.
- Verificat al navegador integrat: la llista s'inverteix, la fletxa i
  el rètol canvien, la preferència queda desada i no hi ha errors de
  consola.

**Eines usades:** Claude Code, servidor local de Python i navegador
integrat, git.

**Costos:** 0 €.

**Problemes:** cap; només ha calgut aixecar el servidor de proves en un
port alternatiu (8001) perquè el 8000 estava ocupat per una altra
sessió.

## 2026-08-11 — Campanya de visibilitat mòbil

**Què s'ha fet:**
- 3 cicles de 8 exploradors + arreglador + revisor (30 agents en total):
  89 problemes de mòbil trobats amb càlculs demostrables i arreglats,
  sempre dins de media queries per no tocar l'escriptori.
- Millores estrella: àlbum d'una pàgina en mòbil, capçalera compacta,
  botó × al Compendi, botonet de restar a l'àlbum, toc llarg per obrir
  el zoom, objectius tàctils de 44px i respecte per reduced-motion.

**Eines usades:** Claude Code (workflow de 30 agents), càlculs WCAG i
d'amplades a mà, git (worktree separat per no interferir amb la sessió
paral·lela d'expansions).

**Costos:** 0 €.

**Problemes:** la sessió paral·lela va canviar la branca del repositori a
mig vol i l'arbre de treball barrejava les dues feines; s'ha resolt
comitejant els fitxers mòbils des d'un worktree separat de git.

## 2026-08-11 — Dotze expansions noves: de Shrouded Fable fins avui

**Què s'ha fet:**
- Cercades a l'API totes les expansions publicades des de *Shrouded
  Fable* (02/08/2024) fins avui: 14 en total, 12 de noves (les altres
  2 ja hi eren i se n'han refrescat les dades i els preus).
- Baixades i registrades les 12 noves amb `tools/fetch_data.py`, en
  cua seqüencial: *Stellar Crown* (175), *Surging Sparks* (252),
  *Journey Together* (190), *Destined Rivals* (244), *Black Bolt*
  (172), *White Flare* (173), *Mega Evolution* (188), *Phantasmal
  Flames* (130), *Ascended Heroes* (295), *Perfect Order* (124),
  *Chaos Rising* (122) i *Pitch Black* (120). Recomptes verificats
  fitxer a fitxer: tots quadren amb el total oficial del set.
- Tema de color nou per a cada set a `temes.js`, triat mirant els
  logotips (color dominant extret amb Python) i ajustat per càlcul
  fins a complir WCAG AA (tots entre 6,2:1 i 12,5:1; mínim 4,5:1).
- **Problema d'art resolt per una via alternativa:** els 4 sets més
  nous (*Ascended Heroes*, *Perfect Order*, *Chaos Rising* i *Pitch
  Black*) no tenen logotip ni símbol a images.pokemontcg.io — el CDN
  serveix el mateix revers de carta genèric per a tots quatre, i al
  menú s'haurien vist idèntics. S'ha afegit a `fetch_data.py` un
  diccionari d'imatges alternatives que apunta als logotips de
  **TCGdex** (assets.tcgdex.net, font oberta i gratuïta); quan
  pokemontcg.io publiqui l'art oficial, només caldrà esborrar
  l'entrada corresponent.
- Verificat al navegador integrat: les 14 expansions al Compendi
  agrupades en dues sèries (la sèrie nova "Mega Evolution" es crea
  sola), scroll intern de la llista funcionant (el panell ja el tenia
  previst i no ha calgut tocar res), canvi d'expansió amb recompte
  exacte i tema aplicat (provat amb *Pitch Black*, *Stellar Crown* i
  tornada a *Shrouded Fable*), i zero errors de consola.
- Millorada la skill `afegir-expansio` amb tot el que s'ha après
  (vegeu Problemes).

**Eines usades:** Claude Code amb la skill `afegir-expansio`, APIs
pokemontcg.io i TCGdex, Python (baixades, extracció de colors i càlcul
de contrast), servidor local i navegador integrat, git.

**Costos:** 0 €.

**Problemes:**
- La cerca per rang de dates a l'API (`releaseDate:[... TO *]`) torna
  HTTP 400: s'ha hagut de baixar la llista completa de sets i filtrar
  per data localment.
- *Stellar Crown* va esgotar els 6 reintents de l'script (errors 502
  seguits de l'API); s'ha tornat a llançar al cap d'uns minuts i ha
  funcionat a la primera.
- *Ascended Heroes* es va baixar abans que la correcció d'imatges fos
  a l'script i s'ha hagut de tornar a baixar perquè el registre agafés
  els logotips de TCGdex.
- El revers de carta genèric dels 4 sets sense art (mateix fitxer per
  a tots, detectat comparant-ne les sumes MD5) hauria fet el menú
  inservible per distingir-los: resolt amb TCGdex com s'explica a dalt.

## 2026-08-11 — Nou document «Reptes» i norma 8

**Què s'ha fet:**
- Creat el document `docs/reptes.md` (les dificultats del projecte
  explicades en prosa per al treball escrit, amb 5 reptes recuperats del
  passat) i afegida la norma 8 al CLAUDE.md: cada procés difícil de fer
  o d'entendre s'hi registra a partir d'ara.
- Els 5 reptes inicials, reconstruïts a partir de l'històric, el diari,
  les decisions i l'historial de git: l'API que fallava (403 i 502) i la
  cau versionada, els dos forats de seguretat de la importació i la
  revisió per capes, el codi impossible d'activar de la fitxa-zoom, les
  dues sessions d'IA en paral·lel (worktrees, rebase i el fitxer
  `tocllarg.js` que hauria trencat la web) i els colors per càlcul amb
  contrast WCAG.
- Entrada 36 a `docs/historic.md` registrant el document nou.

**Eines usades:** Claude Code (assistent d'IA), git (historial com a
font per verificar els fets dels reptes).

**Costos:** 0 €.

**Problemes:** dos reptes candidats recordats de paraula (el debat
Incolor/Normal de l'Eevee i la memòria cau del navegador després d'una
publicació) no apareixen enlloc de la documentació existent i no s'han
pogut redactar amb fets verificables; queden pendents d'afegir amb el
testimoni de l'Edanna si els recorda.

## 2026-08-13 — Arreglat: els preus a zero dels sets nous

**Què s'ha fet:**
- Investigat l'error trobat per l'Edanna (valor i cost a zero a Prismatic
  Evolutions i Mega Evolution): l'API no té preus de Cardmarket per a
  aquests sets. Comprovat amb un recompte per set: sv8pt5, me1 i me2 tenen
  0 preus de Cardmarket però tots els de TCGplayer; me2pt5, me3, me4 i me5
  no tenen cap preu de cap font (el seu bloc de TCGplayer només porta
  l'enllaç, sense preus).
- Tornat a consultar l'API en viu el mateix 13-08 per si ja portava preus
  d'aquests quatre sets: Perfect Order (me3) i Pitch Black (me5) continuen
  sense cap preu; Chaos Rising (me4) i Ascended Heroes (me2pt5) no s'han
  pogut comprovar perquè l'API responia amb errors 500 (les fallades
  intermitents del repte 1), però a la cau tampoc no en tenen cap. Per
  tant, en aquests quatre sets el valor i el cost seguiran sortint a
  0,00 € amb el recompte honest de «cartes sense preu» fins que l'API en
  tingui (queda documentat a D-009).
- Implementada la cadena de reserva (D-009): Cardmarket → TCGplayer
  convertit de dòlars (taxa fixa 0,90) marcat amb «≈» → guió honest.
- Afegida una nota petita al panell d'estadístiques («inclou preus
  aproximats (≈): n») perquè quan el valor o el cost barregen preus
  exactes i convertits, la xifra ho digui.
- Documentat el repte al document de reptes (norma 8).

**Eines usades:** Claude Code, anàlisi de les dades de la cau amb Python,
navegador integrat per verificar, git.

**Costos:** 0 €.

**Problemes:** el descrit — i la lliçó que un zero enganyós és pitjor que
una aproximació marcada honestament. A banda, un avís per al pull request:
aquesta branca (`arregla-preus`) inclou el contingut de la branca `reptes`
que encara no és a `main` (la capçalera i els reptes 1-6 de
`docs/reptes.md`, i l'entrada 36 de l'històric), perquè el repte 7 i
l'entrada 37 no quedin penjats sense els anteriors. Convé fusionar primer
la branca `reptes` i, si en fusionar la segona hi ha conflicte en aquests
dos fitxers (totes dues branques hi afegeixen el mateix text), resoldre'l
quedant-se la versió d'`arregla-preus`, que és la més completa.

## 2026-11-03 — Estudi dels documents oficials del treball de recerca

**Què s'ha fet:**
- Buidats els tres documents que facilita l'institut: `TR orientacions
  2025-27.docx` (el vigent per a la promoció de l'Edanna), `TR orientacions
  2024-26 (1).docx` (el de la promoció anterior) i `Rúbrica Treball recerca
  Batxillerat-2527.xlsm`.
- Creat `treball/requisits-i-rubrica.md`, un resum únic amb el calendari, el
  repartiment de la nota, les tres rúbriques criteri per criteri, les parts
  i el format obligatoris del treball escrit, les condicions que fan
  suspendre, les normes de l'exposició oral i les de citació de fonts.
- Extreta del full de càlcul la fórmula real de la nota, que el document
  d'orientacions no detalla: `0,30 × escrit + 0,35 × oral + 0,15 ×
  seguiment 2n + 0,10 × seguiment 1r + 0,10 × esborrany`, arrodonida a un
  nombre enter. També l'escala de cada criteri (0 / 0,25 / 0,5 / 0,75 / 1) i
  que cada rúbrica té 10 criteris d'1 punt.
- Comparades les dues versions de les orientacions: a la 25-27 l'oral puja
  del 30 % al 35 %, l'escrit baixa del 35 % al 30 %, el seguiment de 2n
  baixa del 25 % al 15 %, apareix un primer esborrany de setembre que val un
  10 % i el tribunal pot abaixar la nota de l'escrit si l'alumne/a no sap
  respondre les preguntes sobre el seu propi treball.
- Llegit el projecte a la llum de la rúbrica: la web és la «part pràctica» i
  val 2 dels 10 punts de la memòria escrita; el diari, les decisions,
  l'històric i els reptes cobreixen els criteris de fonts, de problemes i
  solucions i de valoració crítica; l'abstract ha d'anar en una llengua
  estrangera; les il·lustracions necessiten indicació de la font.

**Eines usades:** Claude Code, Python amb `python-docx` i `openpyxl` per
llegir els documents de Word i el full de càlcul (cap d'ells es pot llegir
com a text pla).

**Costos:** 0 €. Totes dues llibreries ja eren instal·lades.

**Problemes:** dos, tots dos de calendari i de contingut dels documents. El
full de la rúbrica només descriu el nivell màxim de cada criteri (l'1), no
els intermedis, de manera que no se sap exactament què separa un 0,75 d'un
0,5: ho decideix el tribunal. I el calendari de les orientacions 25-27 ja no
dona dates exactes —les fixa l'institut cada curs—, però situa el lliurament
de l'esborrany a mitjans de novembre, el treball definitiu a final de
novembre o primers de desembre i les exposicions orals al desembre. Si la
promoció de l'Edanna és la 25-27, aquestes dates són ara mateix i cal
confirmar-les amb el tutor/a; la planificació del projecte
(`docs/planificacio.md`) encara apunta a «final de setembre de 2026» com a
data límit de la part teòrica i convindria revisar-la.

## 2026-11-03 — Pluja d'idees: els continguts del treball escrit

**Què s'ha fet:**
- Repassat l'històric de procediments (`docs/historic.md`, 38 entrades) i la
  resta de documentació de `docs/` per inventariar quin material hi ha ja
  escrit per a cada tema del treball.
- Comptades les xifres reals del repositori (codi, commits, pull requests,
  branques, agents, documents) per poder-les citar al treball.
- Creat `treball/guio-continguts.md`: l'índex proposat del treball escrit en
  quatre parts i 27 capítols, amb estimació de pàgines, la ubicació de
  cadascun dels quinze temes de la llista de l'Edanna, el que hi falta, el
  que sobra i les decisions pendents.
- Comprovat al repositori què s'ha fet servir de debò i què no, per no
  explicar al treball eines que no s'han utilitzat.

**Eines usades:** Claude Code, git i recompte de línies amb eines de
consola.

**Costos:** 0 €.

**Problemes:** tres troballes incòmodes, totes anotades al guió. La primera:
el marc teòric del treball (què és el vibe coding, d'on surt el terme, qui
l'ha definit, amb quines fonts externes) no està escrit en cap lloc, i és
exactament el que es lliura al primer esborrany que val un 10 % de la nota.
La segona: el projecte no té ni una prova automàtica —tota la comprovació
ha estat manual al navegador i a través d'agents revisors, i l'única cosa
automatitzada és la publicació—, de manera que el capítol de «testing» s'ha
d'escriure reconeixent-ho. I la tercera: els *dynamic workflows* que
apareixien a la llista de temes no s'han fet servir mai en aquest projecte
(no hi ha cap `.claude/workflows/`), i explicar-los com a experiència pròpia
seria inventar; queden com a esment en el capítol del panorama d'eines.
També queda per confirmar amb l'Edanna si els «forks de xats» es van fer
servir de debò o si el que es va fer van ser sessions en paral·lel amb
worktrees, que és l'únic que consta documentat.

## 2026-11-03 — Escrit el marc teòric del treball

**Què s'ha fet:**
- Cercades i verificades fonts externes citables, que era el forat més gros
  que havia detectat el guió de continguts. En surten tres fonts
  institucionals en català (TERMCAT, Departament d'Educació i Universitat de
  Girona) i vuit internacionals.
- Escrita la Part I del treball a `treball/marc-teoric.md`: set capítols
  (què vol dir programar · què és el vibe coding · com funciona el model que
  escriu el codi · d'un xat a un agent · la memòria d'un agent · el panorama
  d'eines · què diu la recerca).
- Creat `treball/fonts.md` amb la bibliografia en el format de l'Annex II de
  les orientacions i amb l'estat de verificació de cada font.
- Afegit el capítol 7 al guió de continguts (`treball/guio-continguts.md`),
  que no estava previst: el treball necessita un apartat sobre l'estat de
  l'evidència abans de començar.
- Guardada una norma nova a la memòria del projecte, a petició de l'Edanna:
  el feedback i les recomanacions no es queden al xat, van sempre a un
  fitxer del repositori.

**Eines usades:** Claude Code, cerca web i lectura de pàgines web.

**Costos:** 0 €.

**Problemes:** dues pàgines no s'han pogut obrir des d'aquest entorn —
l'article d'Ars Technica que transcriu la piulada de Karpathy i la pàgina
oficial de la paraula de l'any de Collins, que ha respost un error d'accés—,
de manera que aquestes dues citacions s'han pres de fonts secundàries
fiables i queden marcades amb un avís a `treball/fonts.md` perquè es
verifiquin abans del lliurament. Passa el mateix amb set dades més (els
estudis de GitClear i CodeRabbit, el cas de Lovable, l'episodi de Replit, el
«setembre etern» de GitHub, les dades de Y Combinator i la citació de Simon
Willison), que s'han llegit a la Viquipèdia i que caldrà citar de
l'original. I un matís de terminologia que també queda anotat: el TERMCAT
diu que el terme «programació per intenció» «s'ha fixat», però no consta que
el seu Consell Supervisor l'hagi normalitzat formalment, així que convé
consultar la Neoloteca abans d'afirmar-ho al treball.

## 2026-11-03 (2a sessió) — Estudi d'usabilitat de la interfície

**Què s'ha fet:**
- Resposta a un dubte de l'Edanna sobre la diferència entre els modes
  Col·lecció i Catàleg (són dos modes de colors, no dos filtres).
- A partir d'una observació seva —«hi ha filtres com raresa, tipus o
  energia que no s'apliquen»— s'ha fet un estudi d'usabilitat complet i
  s'ha desat a `docs/estudi-usabilitat.md`: inventari dels 31 controls de
  la pantalla principal amb la part de la web on té efecte cadascun, vuit
  casos d'ús recorreguts pas a pas, i tres mesures sobre les dades reals.
- S'han documentat nou confusions ordenades per gravetat i una recomanació
  de vuit punts, i s'han analitzat les dues idees que proposava l'Edanna
  (mostrar els filtres només quan tinguin sentit; que el filtre porti a la
  pàgina de l'energia corresponent).
- Afegida l'entrada 9 a `docs/reptes.md` amb la lliçó de mètode.

**Eines usades:** Claude Code (lectura del codi de `app/js/` i tres scripts
de mesura sobre els fitxers de dades de les 14 expansions).

**Costos:** 0 €. No s'ha tocat ni una línia de codi de la web.

**Problemes:** cap problema tècnic. La troballa incòmoda és de disseny: sis
controls de la capçalera no fan res a la vista Àlbum i no ho diuen, i la
paraula «col·lecció» designa tres coses diferents a la mateixa pantalla.
Queda pendent decidir quins punts de la recomanació s'implementen i en quin
ordre; cap canvi de codi no s'ha fet en aquesta sessió.

## 2026-11-03 — Esmenes al marc teòric: l'estudi desactualitzat i la veu del text

**Què s'ha fet:**
- Investigat si l'estudi de METR del juliol del 2025 continua vigent, a
  partir de l'observació de l'Edanna que la tecnologia ha canviat molt des
  del gener del 2026. Trobats i verificats dos documents posteriors a
  metr.org: el canvi de disseny de l'experiment del 24 de febrer del 2026 i
  l'enquesta a treballadors tècnics de l'11 de maig del 2026.
- Reescrit el capítol 7 del marc teòric amb tres precaucions (rigor, data i
  condicions contràries a les d'aquest projecte) en comptes de dues, i amb
  una conclusió nova sobre el valor d'un projecte documentat quan no hi ha
  mesures fiables de les eines actuals.
- Actualitzat `treball/fonts.md`: les tres entrades de METR passen a estar
  verificades, amb les adreces primàries i les xifres exactes, i amb les
  limitacions que reconeixen els mateixos autors.
- Corregida la veu del text: tret un «teniu a les mans» i un «ens cal», i
  corregida una paraula escrita en castellà («conviene» per «convé»).
- Escrits dos apartats nous al guió de continguts: el 10, amb la norma de la
  veu del treball, i l'11, amb l'ordre de la feina que queda.

**Eines usades:** Claude Code, cerca web amb filtre de domini, lectura de
pàgines web, cerca de patrons al text per trobar castellanismes i marques de
primera i segona persona.

**Costos:** 0 €.

**Problemes:** tres, i els tres són de rigor. El primer: diversos blogs
secundaris expliquen el segon estudi de METR com si fos una «reversió» del
resultat o com si l'estudi s'hagués «arxivat», i cap de les dues coses és el
que diu METR; el text del treball s'ha escrit dient només el que diu la
font original, que és que els resultats no són concloents i que canvien el
disseny. El segon: una dada que hi havia al capítol —que els participants
van continuar creient que l'eina els havia accelerat— venia de la
Viquipèdia; s'ha substituït per la xifra equivalent de la font primària, que
és que van sobreestimar l'efecte sobre el seu temps en 40 punts percentuals
de mitjana. I el tercer, el més incòmode: la paraula en castellà que s'havia
escolat al text. És precisament el tipus d'error que fa suspendre un treball
de recerca segons les orientacions, de manera que abans del lliurament cal
una lectura ortogràfica completa feta per una persona, no només la cerca de
patrons que s'ha fet avui.

## 2026-11-03 — L'efecte de llibre en passar pàgina de l'àlbum

**Què s'ha fet:**
- Estudiat com canviava de pàgina la vista d'àlbum (`app/js/album.js`):
  la funció `passarPagina()` repintava el carpesà sencer de cop.
- Implementat el gir del full amb CSS 3D (`perspective`, `rotateY`,
  `transform-style: preserve-3d`, `backface-visibility`) i l'API
  d'animacions del navegador, sense cap llibreria: 520 ms, amb l'eix del
  gir clavat al llom del carpesà i un vel d'ombra que fa l'efecte de
  paper.
- Descobert que la numeració de l'àlbum ja encaixava amb un llibre de
  debò: passar de les pàgines 1-2 a les 3-4 és exactament girar un full,
  perquè el darrere del full que té la pàgina 2 al davant és la pàgina 3.
  Per això el full que volta porta la pàgina vella al davant i la nova al
  darrere, i en acabar es queda al carpesà fent de pàgina esquerra.
- Fet que el gir no repinti res: les pàgines que no volten ja són les
  definitives abans de començar i, en acabar, el full s'assenta al seu
  lloc. Les imatges de les cartes no es tornen a crear ni a descarregar.
- Respectada la preferència d'accessibilitat «redueix el moviment» i
  previst el cas d'un navegador sense animacions: en tots dos casos el
  canvi de pàgina es fa sec i la pàgina continua funcionant igual.
- Verificat al navegador integrat: gir endavant i enrere, quatre clics
  ràpids seguits, vista d'una sola pàgina (mòbil), canvi de vista a mig
  gir, i que els botons + i − i el valor de la col·lecció segueixen bé.
  Cap error a la consola.
- Documentada la decisió (D-010), l'entrada 38 de l'històric i el repte 8.

**Eines usades:** Claude Code, el navegador integrat (congelant
l'animació a mig gir per poder fotografiar-la i mesurar-la), git.

**Costos:** 0 €. Cap servei nou, cap llibreria.

**Problemes:**
- El port 8000 estava ocupat per un altre servidor local que ja corria,
  i per provar aquesta branca va caldre servir-la al port 8002. És només
  cosa de les proves: la web no canvia.
- En vista d'una sola pàgina, el carpesà s'encongia 6 píxels mentre el
  full voltava. El motiu: a sota del full hi deixem una pàgina de
  butxaques buides i invisible perquè el carpesà no es quedi sense res a
  dins, i aquesta pàgina feia una mica menys d'alçada que una de plena.
  Resolt fixant-li l'alçada exacta de la pàgina de debò.

## 2026-11-04 — Revisió del marc teòric amb quatre revisors, i els documents a internet

**Què s'ha fet:**
- Llançats quatre revisors independents i simultanis sobre
  `treball/marc-teoric.md`, amb un criteri cadascun: nivell i claredat,
  síntesi i estructura, rigor de les fonts, i llengua catalana. En total, 79
  troballes.
- Decidit què s'aplicava de cada revisió i reescrit el text en una sola
  passada: de 4.512 a 3.454 paraules, de 7 capítols a 5, i de ~30 xifres a
  13.
- Verificades les nou fonts que quedaven pendents. Tres citacions del text
  eren incorrectes i s'han corregit contra la font primària.
- Reescrit `treball/fonts.md`: ara separa les fonts citades a la Part I de
  les que queden documentades per a les parts següents, amb la clau de
  citació de cadascuna.
- Creat `treball/revisio-marc-teoric.md` amb el registre de la revisió, que
  serveix de material per a la part de metodologia del treball.
- Creat el lector de documents a `app/documents/index.html` i l'script
  `tools/prepara_documents.py`, i connectat al desplegament de GitHub Pages
  perquè `docs/` i `treball/` es publiquin amb la web.

**Eines usades:** Claude Code amb quatre subagents en paral·lel, cerca web
per verificar fonts, i cerca de patrons al text per comprovar que les
correccions de llengua havien quedat aplicades.

**Costos:** 0 € en serveis. (El cost de la subscripció continua pendent de
documentar, i la revisió de rigor l'ha assenyalat com la primera pregunta
que farà el tribunal.)

**Problemes:** tres. El primer, que en reescriure el text per corregir una
paraula en castellà s'hi va tornar a escolar la mateixa paraula
(«conviene»), que es va detectar i corregir a la verificació final: és la
prova que una lectura humana abans del lliurament no és opcional. El segon,
que la navegació a localhost està bloquejada en aquesta sessió, de manera
que el lector de documents s'ha comprovat per HTTP —les quinze rutes
responen correctament— però no visualment. I el tercer, de coordinació: el
pull request #12 d'una altra sessió (l'efecte de llibre de l'àlbum) ja és a
main i toca els mateixos documents compartits, de manera que el pull request
#13 ha quedat en conflicte. A més, una tercera sessió té feina sense desar en
aquesta mateixa carpeta (l'estudi d'usabilitat i el seu repte), que no entra
en aquest canvi. Hi ha una triple col·lisió de numeració a l'històric i als
reptes que cal resoldre conservant-ho tot i renumerant en ordre cronològic,
tal com es va fer a l'entrada 27.

## 2026-11-04 — Punts 1 i 2 de l'estudi d'usabilitat, implementats

**Què s'ha fet:**
- **Punt 1 (àlbum):** la cerca i els filtres ja funcionen a la vista
  d'Àlbum, en forma de ressaltat: les cartes que coincideixen s'encenen amb
  un anell, la resta s'apaguen, i una barra nova diu quantes n'hi ha i a
  quines pàgines, amb fletxes per saltar-hi. «Ordena per» s'amaga a l'àlbum.
- **Punt 2 (desplegables):** les opcions que no donarien cap carta queden
  desactivades, i el missatge de graella buida diu els criteris reals i
  ofereix el botó «Treure els filtres».
- Decisió D-011 registrada a `docs/decisions.md` amb les tres alternatives
  que es van considerar i per què es va triar aquesta.
- Fitxers tocats: `app/index.html`, `app/js/main.js`, `app/js/album.js`,
  `app/js/i18n.js` (textos nous en català, castellà i anglès) i
  `app/css/style.css`.

**Eines usades:** Claude Code i el navegador integrat per provar-ho.

**Costos:** 0 €.

**Problemes:** dos, tots dos de procés. El primer: el navegador servia la
versió antiga dels fitxers (la memòria cau), i durant una estona semblava
que el codi nou no funcionés quan el que passava és que no s'estava
executant; es va resoldre forçant la recàrrega de cada fitxer. El segon,
més interessant, és que la primera idea —«que el filtre et porti a la
pàgina de l'energia»— no es podia fer tal com estava pensada, i es va haver
de mesurar sobre les dades reals per poder-ho dir amb arguments i proposar
l'alternativa.

**Pendent:** els canvis estan al disc però **sense cap commit**, perquè la
còpia de treball tenia alhora feina d'una altra sessió (el workflow de
Pages, `tools/prepara_documents.py` i `app/documents/`). Cal decidir on van.
També ha quedat detectat, de passada, un desbordament horitzontal al mòbil
que ve del panell d'estadístiques (`estad-barra-xifres`), anterior a aquests
canvis i no tocat.

## 2026-11-04 (2a sessió) — Punts 3 a 8 de l'estudi: el vocabulari

**Què s'ha fet:**
- **Punt 3 (noms):** «Visualització» → «Colors», el filtre «Col·lecció» →
  «Què mostro», el panell i el peu diuen «d'aquesta expansió», i «Buidar» →
  «Buidar-ho tot». En català, castellà i anglès.
- **Punt 4:** distintiu amb el nombre de filtres actius al botó «Filtres i
  opcions» del mòbil (la cerca no hi compta: el cercador es veu sempre).
- **Punt 5:** Importar demana confirmació abans de substituir la col·lecció.
- **Punt 6:** canviar d'expansió treu la cerca i els filtres.
- **Punt 7:** «Consulta» → «Només mirar», i la pista del Ctrl+clic surt com
  a missatge en entrar en un mode de marcatge (a escriptori no es veia).
- **Punt 8:** «Versió de les dades» i «Actualitza» agrupats sota «Dades».
- Decisió **D-012** i entrada **46** de l'històric.

**Eines usades:** Claude Code i el navegador integrat.

**Costos:** 0 €.

**Problemes:** dos, tots dos trobats provant-ho i no llegint-ho. El primer:
l'script que fa els canvis tenia un error en el cas d'una línia repetida
—«Consulta» s'escriu igual en català i en castellà— i va enganxar un tros
de text al final del fitxer de traduccions, que el va deixar trencat. Es va
veure de seguida perquè la comprovació de sintaxi va fallar, i a partir
d'aquí s'ha afegit una comprovació nova: que els tres idiomes tinguin
exactament les mateixes claus (ara en són 110 cadascun). El segon: el
missatge de confirmació d'Importar deia «1 cartes». En comptes d'afegir una
frase per al singular, s'ha tret el número: el que importa no és quantes
cartes es perden, sinó que es perden **totes**.

## 2026-11-07 — Els comentaris del marc teòric, llegits i aplicats

**Què s'ha fet:**
- Lectura dels nou comentaris de l'Edanna al pull request #13 sobre
  `treball/marc-teoric.md`.
- Aplicats els vuit que demanaven alguna cosa: tres retallades i cinc
  passatges reescrits o aclarits.
- `treball/fonts.md`: Semafor i Willison baixen a les fonts reservades per a
  les parts següents, perquè el paràgraf que les citava ja no hi és; la
  rebaixa de la paga de l'estudi de METR passa de «dada citada» a «dada
  disponible i no citada»; i la reserva sobre la piulada de Karpathy, que
  abans anava al cos del text, queda documentada a la fitxa de la font.
- Contestat cada fil a GitHub explicant què s'ha fet, i marcats com a
  resolts.
- Entrada **47** de l'històric i repte **10**.

**Eines usades:** Claude Code i l'API de GitHub (`gh`).

**Costos:** 0 € (de subscripció a part, pendent de documentar).

**Problemes:** el gros va ser descobrir que set dels nou fils constaven com a
resolts sense que el text s'hagués canviat: l'Edanna havia entès «Resolve
conversation» com «ja t'ho he enviat». Si la sessió s'hagués fiat de la
marca, s'haurien perdut sis peticions seves. Es va veure comparant la data de
l'últim canvi del fitxer amb la dels comentaris. El segon problema va ser
d'eina i es va resoldre de seguida: el primer intent d'escriure l'script de
substitucions des del terminal va petar per les cometes del text català, i es
va haver de crear el fitxer d'una altra manera.

## 2026-11-10 — La frase de Willison, recuperada

**Què s'ha fet:**
- L'Edanna ha rellegit aquí mateix, al xat, els cinc passatges reescrits del
  marc teòric per comprovar si ara s'entenen.
- Recuperada la frase de Simon Willison al capítol 5, en una sola línia, dins
  de «Què se'n deriva per a aquest treball».
- `treball/fonts.md`: la fitxa de Willison torna a les fonts citades; Semafor
  es queda a les reservades.
- Entrada **48** de l'històric.

**Eines usades:** Claude Code.

**Costos:** 0 € (de subscripció a part, pendent de documentar).

**Problemes:** cap.

## 2026-11-10 (2a sessió) — Els preliminars i la introducció

**Què s'ha fet:**
- Decidit l'índex definitiu (26 capítols en quatre parts) i el pressupost de
  pàgines de tot el treball: 47, dins de les 40-50 previstes.
- Escrit l'esborrany de `treball/preliminars.md`: portada, abstract en
  anglès, esquema de l'índex, presentació i introducció.
- Proposada una definició de «útil» amb tres condicions, que faltava.
- Dues revisions del text: una de fets i referències (vuit correccions) i una
  de claredat i llargada.
- El document nou surt al lector de documents de la web.
- Entrada **49** de l'històric.

**Eines usades:** Claude Code.

**Costos:** 0 € (de subscripció a part, pendent de documentar).

**Problemes:** falten dades que no són al projecte i que no es podien
inventar: l'institut, el tutor o tutora, la motivació personal i els
agraïments. Han quedat marcades al text perquè l'Edanna les doni.

## 2026-11-10 (3a sessió) — Els preus: revisió, segona font i sistema nou

**Què s'ha fet:**
- Revisats els preus de les 14 expansions comparant Cardmarket i TCGplayer
  (`docs/revisio-preus-2026-11-10.md`).
- Tornades a baixar les dades: no arreglava res, el problema era a la font.
- Buscada i provada una segona font, TCGdex (gratuïta, sense clau).
- Definit i programat el sistema de preus de quatre regles (D-013) a
  `app/js/variants.js`; el programa de baixada i el botó «Actualitza» baixen
  ara de les dues fonts.
- Baixada una versió nova de cada expansió amb les dues fonts (les de
  l'agost es conserven).
- Comprovat amb el codi real de la web sobre totes les expansions i al
  navegador, inclòs el botó «Actualitza».
- Entrada **50** de l'històric, decisió **D-013** i repte **11**.

**Eines usades:** Claude Code, `tools/fetch_data.py`, les API de
pokemontcg.io i de TCGdex, Node per a la comprovació.

**Costos:** 0 € (de subscripció a part, pendent de documentar). Uns 40
minuts de feina de la IA.

**Problemes:**
- La primera baixada va ser inútil: pokemontcg.io ja no actualitza
  Cardmarket i quatre expansions hi seguien sense preu.
- La font nova tampoc no és perfecta: en quatre cartes de Surging Sparks
  també porta un preu de Cardmarket erroni. La regla de contrast entre euros
  i dòlars les detecta.
- A la primera prova al navegador, les cartes que només existeixen en holo
  sortien totes com a «preu antic»: la graella demanava el preu d'una
  variant «normal» que aquelles cartes no tenen. Es va veure a la pantalla,
  no a la comprovació automàtica, i es va corregir.
- En aquest repositori hi treballava alhora una altra sessió; aquesta feina
  s'ha fet en una còpia de treball a part per no trepitjar-la.

## 2026-11-10 (4a sessió) — L'índex comentat

**Què s'ha fet:**
- Escrit `treball/index-comentat.md`: l'índex del treball amb una explicació
  d'una a tres línies de cada capítol, per ensenyar-lo a la professora.
- Revisat contra l'històric, els reptes i el marc teòric.
- El document surt al lector de documents de la web.
- Entrada **51** de l'històric.

**Eines usades:** Claude Code.

**Costos:** 0 € (de subscripció a part, pendent de documentar).

**Problemes:** una altra sessió tenia canvis sense desar als mateixos dos
documents (l'entrada 50 de l'històric i la seva del diari). S'ha desat només
la part d'aquesta sessió, sense tocar la de l'altra.

## 2026-11-10 (5a sessió) — La Part III i les captures

**Què s'ha fet:**
- Estudi previ de quines pantalles val la pena ensenyar
  (`docs/estudi-captures-part3.md`).
- Nou captures de la web fetes automàticament amb
  `tools/captures_part3.mjs`, desades a `treball/figures/`.
- Escrit l'esborrany de `treball/part-3-producte.md`: capítols 16 a 21,
  unes 2.100 paraules i set figures.
- El lector de documents de la web ara ensenya les imatges.
- Dues revisions del text: fets (set correccions) i claredat.
- Entrada **52** de l'històric i repte **12**.

**Eines usades:** Claude Code, Chrome sense finestra (ja instal·lat) i
Node.js (ja instal·lat).

**Costos:** 0 € (de subscripció a part, pendent de documentar).

**Problemes:** la primera captura de l'àlbum sortia amb la capçalera tapant
la primera fila de cartes, i es va haver de refer. A les captures de mòbil
s'ha vist un possible defecte del panell d'estadístiques, pendent de
comprovar.

## 2026-11-10 (6a sessió) — La Part III, al dia amb els preus nous

**Què s'ha fet:**
- Ajuntada la feina dels preus (3a sessió) amb la de la Part III.
- Reescrit el capítol 19 amb les dues fonts i la regla de quatre passos.
- Refetes les nou captures amb les dades del 10 de novembre; corregit un
  error del programa de captures.
- Corregides les xifres i descripcions que havien quedat velles a la Part
  III, al guió, a l'índex comentat i a l'estudi de captures.
- El repte de les captures passa a ser el **12** i es mou al final.
- Creat `docs/pendents.md`, la llista de coses pendents.
- Entrada **53** de l'històric.

**Eines usades:** Claude Code; Chrome sense finestra per a les captures.

**Costos:** 0 € (de subscripció a part, pendent de documentar; ara apuntat
a `docs/pendents.md`).

**Problemes:** dues sessions havien escrit alhora als mateixos documents i
havien fet servir el mateix número de repte. La fusió es va haver de
resoldre a mà.

## 2026-11-10 — Les barres d'estadístiques aixafades al mòbil

**Què s'ha fet:**
- Reproduït el defecte que s'havia vist en fer les captures de la Part III:
  a 390 píxels d'amplada, amb 30 cartes marcades i el panell
  d'estadístiques obert, el bloc de barres feia 83 píxels, la barra 2
  píxels, i el recompte sortia 11 píxels fora de la pantalla (la pàgina
  sencera es podia arrossegar de costat).
- Trobada la causa a `app/css/style.css`: al bloc de pantalles de fins a
  480 píxels, el `width: 100%` del bloc de barres no feia res perquè el
  `flex: 1` de la regla general el deixa sense efecte.
- Corregit amb una línia (`flex: 1 1 100%` en lloc de `width: 100%`) dins
  del mateix bloc de mòbil. No s'ha tocat cap regla d'escriptori.
- Comprovat al navegador integrat, mesurant els elements: a 390 píxels la
  barra fa 165 píxels i el recompte acaba dins de la pantalla; a 320 i a
  470 píxels també; a 600 i a 1280 píxels les regles que s'apliquen són
  les mateixes d'abans.
- Fet en una branca pròpia (`arregla-barres-estad-mobil`) i en una carpeta
  de treball a part, perquè una altra sessió feia servir la carpeta
  principal.

**Eines usades:** Claude Code i el seu navegador integrat, amb mides de
pantalla simulades. No s'ha provat en un telèfon de debò.

**Costos:** 0 € en serveis. Uns 20 minuts.

**Problemes:** un, i no era de la web. Per veure la branca nova calia un
segon servidor local, i es va engegar al port 8002 sense saber que una
altra sessió ja en tenia un al mateix port. Windows no va donar cap error:
va deixar els dos servidors escoltant alhora, i el navegador rebia la
pàgina vella, de manera que la correcció semblava no funcionar tot i ser
bona. Es va descobrir comparant el full d'estils que rebia el navegador amb
el del disc, i es va resoldre fent servir un port lliure. Queda explicat a
`docs/reptes.md`.

## 2026-11-11 — La Part II: la metodologia

**Què s'ha fet:**
- Recollits en una fitxa els fets de la Part II (dates, xifres, casos),
  trets del diari, l'històric, les decisions i els reptes.
- Decidit que es mantenen els deu capítols de l'índex (6 a 15), sense
  treure'n ni afegir-ne cap.
- Escrit l'esborrany de `treball/part-2-metodologia.md`: unes 3.400
  paraules i tres taules.
- Dues revisions amb ajudants que no havien escrit el text: fets (sis
  errors corregits i una quinzena de frases ajustades) i claredat.
- Posats al dia l'índex comentat, la llista de pendents i el lector de
  documents.
- Entrada **54** de l'històric.

**Eines usades:** Claude Code, amb tres ajudants: un per a la fitxa de
fets i dos per a les revisions.

**Costos:** 0 € (de subscripció a part, pendent de documentar).

**Problemes:** l'esborrany deia coses que sonaven bé i no eren exactes:
qui havia marcat uns comentaris com a resolts, quines normes s'havien
afegit i quan, o que cada conversa té carpeta pròpia «des de llavors».
Totes es van trobar comparant el text amb els documents. A més, dues
fonts del projecte donen xifres diferents de la revisió del marc teòric
(79 i 96 observacions); queda apuntat a pendents.

## 2026-11-11 (2a sessió) — Comentaris de l'Edanna a la Part II

**Què s'ha fet:**
- Llegits els vuit comentaris del PR 21 i el del PR 19.
- Aplicats cinc: la data d'inici del treball (24 de març del 2026) i
  quatre passatges que no s'entenien.
- Aplicats després els altres quatre: surten de la Part II quatre passatges
  que parlaven del text del treball i no de la web (entrada **56**).
- Comprovat l'estat de les branques després de les fusions: el treball
  escrit no és a `main`.
- Entrada **55** de l'històric.

**Eines usades:** Claude Code.

**Costos:** 0 € (de subscripció a part, pendent de documentar).

**Problemes:** els PR encadenats es van fusionar en un ordre que no porta
la feina fins a la versió principal.

## 2026-11-11 (3a sessió) — El treball escrit, a la versió principal

**Què s'ha fet:**
- Vist que els PR 14 a 21 estaven fusionats però no havien arribat a
  `main`, perquè anaven en cadena i es van fusionar en un altre ordre.
- PR 22: preliminars, Part III i els canvis pendents de la web, a `main`.
- PR 23: la Part II, a `main`.
- Resolts els conflictes del diari, l'històric i els reptes conservant
  totes les entrades.
- Comprovada la web després d'ajuntar-ho: sense errors, i el panell
  d'estadístiques es veu bé a 390 píxels.
- Entrada **58** de l'històric.

**Eines usades:** Claude Code i el seu navegador integrat.

**Costos:** 0 € (de subscripció a part, pendent de documentar).

**Problemes:** un PR pot sortir com a «fusionat» sense que la feina sigui
a la versió principal, si demanava ajuntar-se amb una altra branca. En la
primera comprovació, a més, el navegador ensenyava un full d'estils antic
que tenia desat, i semblava que l'arreglada del mòbil s'havia perdut.

## 2026-11-11 (4a sessió) — El glossari

**Què s'ha fet:**
- Escrit `treball/glossari.md`, amb 30 termes i unes 550 paraules de
  text, a partir de les definicions que ja hi havia a les parts I, II i
  III.
- Comprovat que cada definició i cada número de capítol quadren amb el
  text.
- Posades al dia la taula d'estat dels preliminars i la nota de l'índex
  comentat.
- Entrada **59** de l'històric.

**Eines usades:** Claude Code.

**Costos:** 0 € (de subscripció a part, pendent de documentar).

**Problemes:** cap. El glossari surt una mica més llarg que la pàgina que
tenia assignada.

## 2026-11-11 (5a sessió) — Repassada abans d'entregar a la professora

**Què s'ha fet:**
- Glossari revisat: ordre alfabètic i tres paraules més (30 en total). Se
  li dona una pàgina i mitja al pressupost de pàgines.
- Llegits seguits tots els apartats que s'entreguen i corregides les
  contradiccions entre ells: referències entre parts, dates, xifres,
  títols i paraules sense explicar.
- Actualitzades les notes de l'índex i de l'índex comentat.
- Entrada **60** de l'històric.

**Eines usades:** Claude Code.

**Costos:** 0 € (de subscripció a part, pendent de documentar).

**Problemes:** les parts es van escriure en dies diferents i cadascuna
parlava de les altres tal com estaven aquell dia.

## 2026-11-11 (6a sessió) — Passada d'estil a la Part I

**Què s'ha fet:**
- Reescrita la Part I amb frases més curtes i sense incisos entre guions,
  perquè tingui el mateix to que les parts II i III. El contingut no
  canvia.
- Comparades la versió vella i la nova amb un petit programa: mateixes
  xifres, cites, fonts i noms.
- Entrada **61** de l'històric.

**Eines usades:** Claude Code.

**Costos:** 0 € (de subscripció a part, pendent de documentar).

**Problemes:** cap.

## 2026-11-11 (7a sessió) — El document d'entrega en Word

**Què s'ha fet:**
- Escrit `tools/munta_entrega.py`, que ajunta els textos en un sol Word i
  en treu les notes internes.
- Afegida una pàgina de guia al principi: què hi ha, en quin estat i què
  falta.
- Comprovat el resultat: s'ha buscat dins del Word qualsevol resta de notes
  o de format, i s'ha obert amb Word per veure'n les pàgines (44).
- Entrada **62** de l'històric.

**Eines usades:** Claude Code, Python amb la biblioteca python-docx (ja
instal·lada) i Microsoft Word (ja instal·lat).

**Costos:** 0 € (de subscripció a part, pendent de documentar).

**Problemes:** a l'ordinador no hi havia cap programa per convertir els
textos a Word directament, i s'ha hagut de fer la conversió a mida.

## 2026-11-11 (8a sessió) — Les dades que només tenia l'Edanna

**Què s'ha fet:**
- Llegida la proposta inicial de l'Edanna (un document de Word del març).
- Fetes les preguntes dels buits «PER OMPLIR», per tandes, i omplerts amb
  les seves respostes: portada, motivació, agraïments, objectius i inici
  del treball.
- Actualitzada la pàgina de guia del document d'entrega.
- Amb més respostes: el primer tutor a la presentació, el pare al
  capítol 14 i dos passatges fora.
- Repassat què diu el text que ha fet l'autora, i apuntades a pendents
  tres coses que el tribunal pot preguntar.
- Dit al text que el compte de GitHub i el projecte anterior són del
  pare de l'autora.
- Afegit al capítol 15 com va veure l'Edanna el cost de 0,00 €: marcant
  col·leccions, amb cartes sense preu.
- Repassades les mencions del pare de l'autora: consta com a propietari
  del compte de GitHub i com a ajuda per revisar la web.
- Consultada la pàgina oficial de preus de l'eina i afegit al capítol 21
  el preu del pla més barat, amb la font.
- Entrades **63** a **67** de l'històric.

**Eines usades:** Claude Code.

**Costos:** 0 € (de subscripció a part, pendent de confirmar).

**Problemes:** el cost de la subscripció que diu l'Edanna (20 euros al
mes) no quadra amb el nom del pla que informa l'eina, i no s'ha escrit al
treball fins que es confirmi.

## 2026-11-11 (9a sessió) — El document unificat i els comentaris de l'Edanna

**Què s'ha fet:**
- El programa que munta el Word fa ara també un sol fitxer de text amb tot
  el treball (`treball/revisio-tot-junt.md`), per revisar-lo d'una tirada.
- PR 25, contra `main`, amb aquest fitxer i els canvis que havien quedat
  fora del PR 24.
- Aplicats els quatre comentaris de l'Edanna (un al PR 24 i tres al 25).
- Entrada **68** de l'històric.

**Eines usades:** Claude Code i el seu navegador integrat.

**Costos:** 0 € (de subscripció a part).

**Problemes:** els comentaris de l'Edanna no es veien. A GitHub, un
comentari fet dins d'una revisió queda com a esborrany fins que la revisió
s'envia, i mentrestant només el veu qui l'ha escrit.

## 2026-11-11 (10a sessió) — Revisió de llegibilitat

**Què s'ha fet:**
- Llegit tot el document unificat buscant paràgrafs massa tècnics per a
  una persona de 17 anys.
- Llista de 15 punts, amb propostes, a `treball/revisio-llegibilitat.md`.
- Proposta de reescriptura dels 15 punts, amb el text d'ara i el nou, a
  `treball/proposta-llegibilitat.md`, per acceptar-los un per un.
- L'Edanna els accepta tots: aplicats als textos i document unificat
  regenerat.
- Passada d'estil: 49 frases fetes de les correccions de la IA, reescrites
  amb un to més planer (entrada **70** de l'històric).
- Revisats tots els canvis i el format del Word, i arreglat el programa
  que el munta (entrada **71**). El Word nou és a l'escriptori.
- Entrada **69** de l'històric.

**Eines usades:** Claude Code.

**Costos:** 0 € (de subscripció a part).

**Problemes:** cap.

## 2026-11-11 (11a sessió) — Com s'explica que el Word ve d'un .md

**Què s'ha fet:**
- Dubte: si el Word es genera de cop, el professor pot veure a les
  propietats del fitxer que no té historial d'edició. Es decideix
  explicar-ho al treball en lloc d'amagar-ho.
- Paràgraf nou al final del capítol 13, amb el text proposat per
  l'Edanna, i document unificat regenerat (entrada **72** de l'històric).
- Word regenerat amb el paràgraf nou, i pull request 27 obert.
- Les propietats del Word ara porten el nom de l'autora i el títol del
  treball, i no el nom de l'eina (entrada **73**).
- L'Edanna retoca el Word a mà. Es compara amb el generat i es passa el
  canvi al repositori: a la taula de la guia, el marc teòric passa
  d'«Esborrany revisat» a «Esborrany», i es treu la frase que explicava la
  marca [PENDENT].

**Eines usades:** Claude Code.

**Costos:** 0 € (de subscripció a part).

**Problemes:** cap.

## 2026-11-21 — L'enquesta d'usuaris: unificar les respostes

**Què s'ha fet:**
- L'Edanna va passar una enquesta sobre la web amb Microsoft Forms, en dos
  formularis (català i castellà), del 15 al 18 de novembre. Hi han respost
  33 persones: 25 en català i 8 en castellà.
- S'han ajuntat els dos Excels que dona el Forms en un de sol, amb un
  programa nou. El programa passa les respostes del castellà al català
  perquè es puguin comptar juntes, i en treu quatre fulls: les respostes,
  les estadístiques, les notes per perfil i les respostes escrites.
- Primers números: valoració global de 8,7 sobre 10; facilitat d'ús de
  4,64 sobre 5; disseny i filtres, 4,39; confiança per desar-hi la
  col·lecció, 4,16. 29 de 33 entenen de seguida per a què serveix; ningú
  ha perdut dades. 21 de 33 l'han provat només amb el mòbil.
- Llista de millores demanades, per prioritat. La primera: el clic sobre
  la carta i el selector «Marcar» confonen (tres persones ho descriuen).
- Proposta de com entra l'enquesta al treball escrit: al capítol 23, amb
  un annex. Encara no s'ha aplicat.
- Entrada **74** de l'històric.

**Eines usades:** Microsoft Forms (l'enquesta, feta per l'Edanna), Claude
Code, Python amb la llibreria openpyxl (per llegir i escriure els Excels).

**Costos:** 0 € (de subscripció a part).

**Problemes:**
- Els dos formularis no tenien les respostes escrites igual («Sí, de vez
  en cuando» / «Sí, de tant en tant»): ha calgut una taula
  d'equivalències.
- Al formulari castellà, la pregunta de la pantalla fa dues preguntes de
  sentit contrari en una, i un «no» s'hi pot entendre de dues maneres.
  Aquelles 8 respostes no es fan servir per a aquesta pregunta.
- L'Excel unificat i el programa no s'han pujat al repositori, que és
  públic: té l'edat de cada persona i tot el que va escriure, i cal
  decidir abans si es pot publicar.

## 2026-11-21 (2a sessió) — Les millores de l'enquesta, en paral·lel

**Què s'ha fet:**
- Es decideix fer les millores que demana l'enquesta abans de l'entrega, i
  fer-les alhora: una conversa coordinadora i una conversa per tema, cada
  una en una còpia pròpia del projecte i en una branca pròpia.
- Abans de començar es prenen quatre decisions: treure el selector
  «Marcar» (D-014), afegir tot el bloc Scarlet & Violet i no només la 151
  (D-018), posar les cartes que no es tenen en un gris més clar (D-020) i
  fer un tema clar amb interruptor (D-022).
- En surten vuit *pull requests*, del 28 al 35, tots fusionats a la versió
  principal la nit del 21 al 22 de novembre. Les sessions següents
  d'aquest diari expliquen què ha fet cadascun.
- Cada conversa deixa el seu text per al diari, l'històric, les decisions
  i els reptes en un fitxer a part, perquè les converses no comparteixen
  memòria i no poden escriure totes alhora als mateixos documents.
- Entrada **75** de l'històric.

**Eines usades:** Claude Code, amb diverses converses alhora i subagents
per revisar cada canvi.

**Costos:** 0 € (de subscripció a part).

**Problemes:**
- El sistema de permisos de l'eina va bloquejar la fusió automàtica dels
  *pull requests* a diverses converses. Les va fusionar la conversa
  coordinadora.
- El tema clar es va comprovar abans que entrés la brillantor holo, i per
  tant no es va veure com quedaven juntes. Es va comprovar després, a la
  sessió del mòbil.
- Tot el que és del mòbil s'ha comprovat només amb una pantalla simulada.
  Cap canvi s'ha provat en un telèfon de debò.

## 2026-11-22 — El clic sobre una carta i el selector «Marcar» (PR 28)

**Què s'ha fet:**
- S'ha arreglat la queixa més repetida de l'enquesta: amb un mode de
  marcar actiu, clicar una carta l'afegia a la col·lecció en lloc
  d'ensenyar-la, i si la carta no tenia aquella variant semblava que no
  passava res. La drecera per veure-la (Ctrl+clic, o mantenir el dit al
  mòbil) no la va descobrir ningú.
- S'ha tret del tot el selector «Marcar»: ara clicar (o tocar) una carta
  sempre l'obre en gran, tant a la graella com a l'àlbum, i les còpies
  s'afegeixen i es treuen amb els botons + i − de cada carta i de la
  finestra gran.
- Una frase que explica què és una carta **reverse holo**, perquè 10 dels
  33 enquestats (8 dels 15 que no col·leccionen) no entenien la diferència
  amb la normal. Surt a la finestra gran de les cartes que en tenen, amb
  una icona d'informació, i també en passar el ratolí pel nom «reverse».
- Fletxes ‹ › a la finestra gran per passar a la carta anterior o següent
  sense tancar-la (també amb les fletxes del teclat o lliscant el dit al
  mòbil). Segueixen l'ordre i els filtres que hi havia en obrir-la.
- En canviar de Graella a Àlbum (o a l'inrevés) ja no es torna al
  principi: l'altra vista s'obre on és la carta que s'estava mirant.
- Entrades **76** a **79** de l'històric, decisió D-014 i repte 14.

**Eines usades:** Claude Code (model Opus 5.5) en una conversa pròpia; un
segon agent va revisar el canvi abans de publicar-lo. Comprovat al
navegador integrat en mida d'ordinador i de mòbil (390 px).

**Costos:** 0 € (de subscripció a part).

**Problemes:** treure una peça que tocava molts llocs (graella, àlbum,
estils, textos en tres idiomes, ajudes del Ctrl+clic i del toc llarg) sense
deixar codi mort. I decidir quina és «la carta que miraves» en canviar de
vista: s'ha triat la primera carta que es veu almenys mig sencera a dalt de
la pantalla.

## 2026-11-22 (2a sessió) — El cercador (PR 29)

**Què s'ha fet:**
- El cercador de cartes i el d'expansions ara busquen **per proximitat**:
  troben el que busques encara que hi hagi errors d'escriptura, lletres
  que falten o sobren, accents o majúscules diferents («picachu» →
  Pikachu, «charizar» → Charizard, «shrouded fabel» → Shrouded Fable).
  Els resultats exactes i els que comencen igual surten primer; el número
  de carta es continua buscant exacte.
- Sota la graella apareix una secció nova, **«A altres expansions»**, amb
  les cartes que coincideixen amb la cerca a les altres expansions. Un clic
  a una d'aquestes cartes obre la seva expansió i hi porta directament.
  Respon a les dues persones de l'enquesta que no trobaven una carta
  perquè no sabien de quina expansió era.
- Entrades **80** i **81** de l'històric, decisions D-015 i D-016 i
  repte 15.

**Eines usades:** Claude Code (una conversa dedicada al cercador).

**Costos:** 0 € (de subscripció a part).

**Problemes:** cap de greu. Calia evitar que paraules curtes ho trobessin
tot (decisió D-015) i que la web no es fes més pesada en obrir-la.

## 2026-11-22 (3a sessió) — Les dades: 8 expansions més, d'on surten els preus i un «Actualitza» que falla bé (PR 30)

**Què s'ha fet:**
- **8 expansions noves**, totes les del bloc Scarlet & Violet que faltaven
  abans de Shrouded Fable: Scarlet & Violet, Paldea Evolved, Obsidian
  Flames, 151, Paradox Rift, Paldean Fates, Temporal Forces i Twilight
  Masquerade. La web passa de 14 a 22 expansions. La 151 l'havia demanada
  una persona a l'enquesta, i una altra demanava «més cartes». Cada
  expansió nova té el seu color (tema) triat a partir del logotip, amb el
  contrast comprovat per càlcul.
- **D'on surten els preus.** Al panell d'estadístiques, just sota «Les
  cartes que en tens valen», ara hi diu que els preus són aproximats, que
  surten de Cardmarket i TCGplayer (a través de TCGdex i pokemontcg.io) i
  de quin dia són. Un desplegable «Com es calculen?» ho explica en dues
  frases. Ho demanava un col·leccionista actiu que no se'n refiava. El peu
  de la pàgina ara també diu les dues fonts (abans només en deia una).
- **El botó «Actualitza» falla bé.** Un usuari deia que «alguns cops falla
  la connexió a la API». Ara la web ho torna a provar sola diverses
  vegades durant un minut, avisa a cada intent, i si no se'n surt explica
  el motiu en paraules planeres (no hi ha internet, el servidor triga
  massa, massa actualitzacions seguides, el servidor està caigut...) i
  recorda que continues veient les dades d'abans, que no s'han tocat.
- Entrades **82** a **84** de l'històric, decisió D-018 i repte 16.

**Eines usades:** Claude Code (Opus 5.5) com a orquestrador, amb subagents
per triar els colors dels temes i per revisar el codi; el programa del
projecte `tools/fetch_data.py` per baixar les dades; el navegador integrat
per comprovar-ho tot en mida d'ordinador i de mòbil (390 px).

**Costos:** 0 €. Les dues fonts de dades (pokemontcg.io i TCGdex) són
gratuïtes.

**Problemes:**
- L'API de pokemontcg.io ha fallat contínuament durant la baixada (errors
  500, 502 i 503). A Temporal Forces van caldre 5 intents seguits, i
  Twilight Masquerade va esgotar els 6 intents dues vegades i es va haver
  de tornar a provar al cap d'uns minuts. Aquest mateix comportament és el
  que feia fallar el botó «Actualitza»: abans només esperava uns 9 segons
  en total abans de rendir-se, i ara n'espera un minut.
- A Scarlet & Violet (la primera expansió del bloc) tots els preus sortien
  com a «aproximats». Investigant-ho es va veure que TCGdex, en aquesta
  expansió, guarda els preus a la carta sencera i no a cada variant, i el
  programa els perdia. Es va arreglar sense canviar el format de les dades
  i ara 438 de les 444 peces tenen preu de Cardmarket al dia.
- Les dades pesen: `app/data/` creix de 17,1 MB a 26,5 MB (+9,4 MB, uns
  1,2 MB per expansió). No fa més lenta la web, perquè només es baixa
  l'expansió que es mira, però el repositori sí que creix: si algun dia
  s'acosta al límit recomanat de GitHub Pages (1 GB), caldrà esborrar
  versions antigues.

## 2026-11-22 (4a sessió) — L'índex lleuger de la cerca (PR 31)

**Què s'ha fet:**
- La cerca «A altres expansions» ja no baixa totes les expansions senceres
  a la primera cerca. Ara baixa un sol fitxer petit,
  `app/data/index-cerca.json`, que només té el número i el nom de cada
  carta. Amb les 22 expansions, la primera cerca passa de baixar uns
  20,7 MB (1,44 MB comprimits, en 44 peticions) a 92 KB (27 KB comprimits,
  en una sola petició): unes 50 vegades menys.
- L'expansió sencera només es baixa quan es clica un resultat, que és quan
  de debò es necessita.
- El programa que baixa les dades (`tools/fetch_data.py`) torna a fer
  l'índex cada cop que s'afegeix o s'actualitza una expansió.
- Entrada **85** de l'històric i decisió D-017.

**Eines usades:** Claude Code.

**Costos:** 0 € (de subscripció a part).

**Problemes:** cap de greu. Calia que la cerca continués sent correcta
quan l'usuari actualitza una expansió des del navegador (decisió D-017).
La decisió anterior (D-016, baixar les expansions senceres) va quedar
superada el mateix dia, quan les expansions van passar de 14 a 22.

## 2026-11-22 (5a sessió) — La capçalera, els filtres i les cartes apagades (PR 32)

**Què s'ha fet:**
- **El botó per canviar d'expansió ara es veu.** Tres persones no van
  descobrir que, per canviar d'expansió, calia clicar el logotip, i una va
  pensar que la web només tenia Shrouded Fable. Ara el logotip va dins un
  botó de debò, amb fons, vora i el text «Canvia d'expansió ▾». Al mòbil,
  el text queda sota el logotip.
- **Botó «Treu tots els filtres».** Surt només quan hi ha alguna cerca o
  algun filtre actiu, i amb un clic ho torna tot a l'inici: el cercador,
  «Què mostro», la raresa, el tipus d'energia i la categoria. L'ordre i la
  vista no es toquen, perquè no amaguen cap carta. El mateix botó surt al
  missatge de «cap carta no coincideix».
- **«Colors» passa a dir-se «Cartes que no tinc».** Les dues opcions són
  ara «Apagades» i «En color» (abans «Col·lecció» i «Catàleg», que no
  s'entenien). Està en català, castellà i anglès.
- **Les cartes que no tens es veuen més clares.** Segueixen en gris, perquè
  es distingeixin d'un cop d'ull de les que tens (que són en color), però
  ja no són gairebé negres: es reconeix el Pokémon i es llegeix el nom,
  fins i tot a les cartes fosques.
- Entrades **86** a **89** de l'històric, decisions D-019 i D-020 i
  repte 17.

**Eines usades:** Claude Code (Opus 5.5), en una conversa pròpia. Un segon
agent va revisar el canvi abans de publicar-lo. Comprovat al navegador
integrat en mida d'ordinador i de mòbil (390 px), a la graella i a l'àlbum,
i amb dos temes d'expansió (Shrouded Fable i Prismatic Evolutions).

**Costos:** 0 € (de subscripció a part).

**Problemes:** al mòbil, el botó nou d'expansions, amb el text al costat
del logotip, no hi cabia: sortia 17 píxels per fora de la pantalla. Es va
resoldre posant el text sota el logotip en pantalles estretes.

## 2026-11-22 (6a sessió) — Les cartes holo brillen al zoom (PR 33)

**Què s'ha fet:**
- Una persona de l'enquesta demanava «zooms de cartes holo amb efectes de
  brillantor». Ara, quan obres una carta en gran i és holo o reverse holo,
  la carta brilla. A l'ordinador s'inclina una mica i el reflex de colors
  segueix el ratolí. Al mòbil segueix el dit i, si no la toques, la
  brillantor es mou sola, a poc a poc.
- Les cartes holo brillen només a la il·lustració i les reverse a tot el
  marc menys la il·lustració, com les de veritat. Les cartes «ex» i les
  rareses altes brillen senceres, i les més rares porten a més una mica de
  purpurina.
- Entrada **90** de l'històric i decisió D-021.

**Eines usades:** Claude Code (Opus 5.5) com a orquestrador, amb un
subagent per revisar el codi; el navegador integrat per provar-ho en mida
d'ordinador i de mòbil. Tot està fet amb CSS i JavaScript propis: no s'hi
ha afegit cap llibreria ni cap imatge.

**Costos:** 0 €.

**Problemes:** la primera versió de la reverse amb prou feines es veia
sobre els marcs de colors clars, i se n'ha hagut d'apujar la intensitat.
També es va veure que les cartes «ex» tenen la il·lustració a tota la
carta, i limitar-ne la brillantor al requadre de dalt quedava estrany.

## 2026-11-22 (7a sessió) — El tema clar (PR 34)

**Què s'ha fet:**
- La web ja es pot veure en **tema clar**, a més del fosc de sempre. A
  l'enquesta, una persona va demanar poder canviar de fosc a clar i una
  altra trobava la web «massa fosca». A la capçalera, al costat de
  l'idioma, hi ha un interruptor nou, «Tema: Clar / Fosc». La tria es
  recorda. Mentre l'usuari no tria res, la web fa servir el que tingui
  posat el dispositiu, i hi canvia sola si el dispositiu canvia. En obrir
  la pàgina no hi ha cap parpelleig: el tema es decideix abans que es
  pinti res.
- Per fer-ho, primer un agent va fer l'inventari de tots els colors
  escrits directament dins dels estils (una trentena: ombres, l'àlbum, el
  plàstic de les butxaques, la capçalera...). Tots van passar a ser
  **variables de color** amb dos jocs de valors, un de fosc i un de clar.
  El tema fosc ha quedat exactament igual que abans, i s'ha comprovat
  valor per valor.
- Cada expansió té el seu color propi, i aquests colors estan pensats per
  a fons fosc: sobre blanc, un rosa pàl·lid o un groc no es llegirien. En
  lloc d'escriure a mà 22 paletes noves, la web calcula la versió clara de
  cada color: conserva el to i l'enfosqueix pas a pas fins que arriba al
  contrast mínim que demana la norma d'accessibilitat (4,5:1). Les cartes
  que no tens continuen sortint en gris, també sobre fons clar.
- Entrades **91** a **93** de l'històric, decisió D-022 i repte 18.

**Eines usades:** Claude Code (Opus 5.5) com a orquestrador. Un agent
(Sonnet) va fer l'inventari de colors i un altre (Opus), que no havia
escrit el codi, va revisar el canvi abans de publicar-lo. Comprovat al
navegador integrat en mida d'ordinador i de mòbil (390 px), en clar i en
fosc, amb dues expansions de to diferent (Shrouded Fable, lila, i
Prismatic Evolutions, daurat).

**Costos:** 0 € (de subscripció a part).

**Problemes:**
- Al mòbil, els botons Clar / Fosc quedaven esclafats perquè els botons
  d'aquest tipus es reparteixen l'amplada. Es va arreglar donant-los una
  mida pròpia.
- Les cartes apagades sobre fons clar es fonien amb el blanc de la fitxa
  i es va haver d'ajustar el gris.
- El tema clar es va comprovar abans que entrés la brillantor holo
  (PR 33). Com queden juntes es va mirar després, a la sessió del mòbil.

## 2026-11-22 (8a sessió) — La web al mòbil (PR 35)

**Què s'ha fet:**
- Revisió de la web al mòbil, perquè a l'enquesta 21 de 33 persones la
  van provar només amb el telèfon, hi posaven notes més baixes (8,5
  contra 8,9) i sis deien que «no es veu bé a la pantalla». S'ha
  recorregut la web en pantalles de 320, 360, 390 i 430 píxels d'ample, en
  vertical i apaïsat, amb tema clar i fosc, i un subagent ha revisat el
  codi buscant els problemes que un navegador d'ordinador no ensenya.
- **Primera pantalla amb cartes:** abans la primera carta sortia a 911
  píxels de dalt (més avall que tota la pantalla d'un mòbil); ara surt a
  290. La capçalera s'ha compactat (l'idioma i el tema van a dins de
  «Filtres i opcions», i «Graella/Àlbum» comparteix fila amb aquest botó) i
  les estadístiques comencen plegades al mòbil.
- **Accés ràpid des de qualsevol punt:** quan s'ha baixat i la capçalera ja
  no es veu, surten dos botons rodons a baix a la dreta: la lupa porta al
  cercador (amb el teclat obert) i la fletxa torna a dalt de tot.
- **Botons per al dit:** els botons + i − de les cartes passen de 27 a 40
  píxels (44 de zona tàctil) i els del zoom a 44.
- **Àlbum:** les cartes de l'àlbum passen de 95 a 110 píxels d'ample i
  l'àlbum comença just sota la capçalera.
- **Detalls d'iPhone i Android:** el menú «Desa la imatge» ja no surt en
  mantenir el dit sobre una carta, no apareix el requadre gris a cada toc,
  la lletra no s'engrandeix sola en posar el mòbil apaïsat, i el botó de
  tancar del zoom respecta la barra d'estat.
- **Error trobat de passada:** el panell de canviar d'expansió sortia
  enganxat al cantó de dalt a l'esquerra en lloc de centrat (també a
  l'ordinador). Ara surt centrat.
- Es comprova la brillantor holo sobre el tema clar, que no s'havia pogut
  mirar abans: es veu bé.
- Entrades **94** a **96** de l'històric, decisió D-023 i repte 19.

**Eines usades:** Claude Code (amb subagents per a l'auditoria del codi i
la revisió), navegador integrat amb simulació de mòbil.

**Costos:** 0 € (de subscripció a part).

**Problemes:** el navegador de l'ordinador només *simula* un mòbil. No pot
provar el teclat de debò, la barra d'adreces que s'amaga, l'osca, els
gestos del sistema ni el menú d'iOS. Per això queda una llista de
comprovació de 14 passos per fer amb un telèfon de debò
(`docs/prova-mobil.md`), que encara no s'ha fet. Quatre propostes de
disseny no s'han aplicat i són a `docs/pendents.md`.

## 2026-11-22 (9a sessió) — La documentació de les millores

**Què s'ha fet:**
- Els vuit fitxers que havien deixat les converses de millores
  (`docs/canvis-enquesta/`) s'han passat a aquest diari, a l'històric
  (entrades 74 a 96), a les decisions (D-014 a D-023) i als reptes (14 a
  19), amb la numeració que toca. La carpeta s'ha esborrat.
- En passar-los s'han corregit dues xifres contra les dades de
  l'enquesta: la queixa del clic la descriuen tres persones (un fragment
  en deia quatre), i la 151 la demana expressament una persona (una altra
  demana «més cartes»).
- La llista de 14 passos per provar la web amb un telèfon de debò passa a
  `docs/prova-mobil.md`.
- `docs/pendents.md`, al dia: les proves amb usuaris passen a «Fet», i hi
  entren les propostes no aplicades del mòbil, les línies de futur de
  l'enquesta i la feina de posar el treball escrit al dia amb la web nova.
- Entrada **97** de l'històric.

**Eines usades:** Claude Code.

**Costos:** 0 € (de subscripció a part).

**Problemes:** el treball escrit descriu la web d'abans de les millores
(14 expansions, el selector «Marcar», el control «Colors», sense tema
clar). Les parts II i III i les captures s'han de posar al dia, i no s'ha
fet en aquesta sessió: ho ha de decidir l'autora.

## 2026-11-22 (10a sessió) — Les propostes del mòbil i un repàs sencer

**Què s'ha fet:**
- Les quatre propostes que havien quedat sense aplicar a la sessió del
  mòbil, ara decidides:
  - **Àlbum llegible al mòbil:** es van provar dues opcions. Amb pàgines
    de dues columnes les cartes es llegien, però cada pàgina feia una
    pantalla i mitja (1.304 píxels) i la novena carta quedava sola. Amb
    tres columnes i el **nom escrit sota cada carta** (el número ja hi
    era), la pàgina sencera cap a la pantalla (uns 650 píxels) i es
    llegeix sense obrir la carta. S'ha triat aquesta (decisió D-024). A
    l'ordinador l'àlbum no canvia.
  - **El motiu del preu «≈» al zoom:** en obrir una carta en gran hi surt
    el preu i, si porta «≈», una nota amb el motiu, en els tres idiomes.
  - **Lliscaments des de la vora:** el zoom i l'àlbum no fan cas dels que
    comencen a menys de 24 píxels de la vora, que són el gest d'anar
    enrere del telèfon.
  - **Botons ressaltats després d'un toc:** tots els efectes de passar el
    ratolí per sobre ara només s'activen amb un ratolí de debò.
- Repàs sencer de la web al mòbil (320, 360, 390 i 430 píxels, apaïsat,
  tema clar i fosc) fet per un subagent amb el navegador. Se n'han arreglat
  tres coses: en anar a una carta d'una altra expansió, la carta podia
  quedar mig fora de la pantalla; els botons flotants tapaven el text del
  peu; i «Com es calculen?» era massa petit per tocar-lo amb el dit.
  El ressaltat de la carta on s'arriba dura una mica més.
- `docs/prova-mobil.md` posat al dia (passos 6, 8 i 10).
- Entrades **98** a **101** de l'històric i decisió **D-024**.

**Eines usades:** Claude Code (subagents per al repàs i la revisió),
navegador integrat amb simulació de mòbil.

**Costos:** 0 € (de subscripció a part).

**Problemes:** el mòbil apaïsat no es pot simular com a pantalla tàctil,
així que la prova amb un telèfon de debò continua pendent. Queden
apuntades al pull request algunes coses menors i dubtoses que ha trobat el
repàs (el selector d'expansions a 320 píxels, el zoom que necessita
desplaçament en pantalles molt petites, els botons flotants que poden
tapar un + de la columna dreta).

## 2026-11-22 — Els botons + i − diuen què fan (accessibilitat)

**Què s'ha fet:**
- Els botons **+** i **−** de cada carta (a la graella i a la carta en
  gran) només mostraven el símbol, i un lector de pantalla (el programa
  que llegeix la web en veu alta a les persones cegues) deia «més» o
  «menys» sense dir de quina carta. Ara cada botó porta un nom amagat que
  sí que es llegeix: «Afegeix una Joltik normal», «Treu una Joltik
  reverse». És en els tres idiomes i canvia amb l'idioma i en passar de
  carta. És un dels criteris de la norma d'accessibilitat WCAG (4.1.2:
  tot control ha de tenir un nom).
- En prémer + o −, el lector anuncia només el número nou, sense llegir
  tota la fitxa.
- Un subagent ha repassat tots els altres botons que només tenen una
  icona (la creu de tancar, les fletxes, els botons flotants del mòbil,
  l'ordre del selector d'expansions): ja tenien nom i es tradueixen bé.
- El missatge d'estat («Carregant...», errors d'«Actualitza») ara també
  s'anuncia al lector de pantalla.
- No hi ha cap canvi visual.
- Entrades **106** i **107** de l'històric.

**Eines usades:** Claude Code (un subagent per a l'inventari de botons i
un altre per a la revisió), navegador integrat llegint l'arbre
d'accessibilitat (el que «veu» un lector de pantalla) en català i en
anglès.

**Costos:** 0 € (de subscripció a part).

**Problemes:** cap de greu. Calia vigilar un detall: si el número de
totes les cartes es tornés a escriure a cada canvi, el lector podria
anunciar-los tots; ara només es reescriu el que canvia.

## 2026-11-22 (12a sessió) — Tres detalls menors del mòbil

**Què s'ha fet:**
- Un panel de tres revisors va decidir quins dels punts menors que havia
  deixat el repàs del mòbil es feien. Se n'han fet dos i se n'ha comprovat
  un:
  - **Selector d'expansions a 320 píxels:** les files passen de 111 a 53
    píxels (s'amaga la línia de sèrie i data, i el nom ocupa com a molt
    dues línies). Se'n veuen cinc senceres en lloc de dues i mitja. A 390
    píxels i a l'ordinador no canvia res.
  - **Peu tapat per la lupa:** l'espai de sota del peu ara surt amb la
    mateixa condició que els botons flotants.
  - **Mòbil apaïsat:** comprovat amb tàctil de debò a 740×360 i 667×375,
    i a 844×390 forçant les regles de pantalla tàctil del full d'estils
    (el navegador integrat no simula pantalla tàctil per sobre de 768
    píxels d'ample). Els filtres queden plegats, els botons fan 44 píxels i
    la primera carta surt a la primera pantalla. El zoom i l'àlbum es fan
    servir bé, tot i que cal desplaçar per dins.
- Els dos punts descartats pel panel, i la pàgina de l'àlbum en apaïsat,
  queden a `docs/pendents.md` com a coneguts i acceptats.
- Entrades **104** i **105** de l'històric.

**Eines usades:** Claude Code, navegador integrat amb simulació de mòbil.

**Costos:** 0 € (de subscripció a part).

**Problemes:** el navegador integrat no pot simular un mòbil apaïsat gran
amb pantalla tàctil; s'ha fet amb mides més petites i forçant les regles
del full d'estils. La prova amb un telèfon de debò continua pendent.

## 2026-11-14 i 2026-11-22 — Galetes: en guarda? les pregunta?

**Què s'ha fet:**
- Pregunta: la web guarda galetes sense demanar-ho? Es revisa el codi.
- Resultat: cap galeta ni analítica. Només `localStorage` (col·lecció i
  preferències), que és exempt d'avís perquè és imprescindible. Apuntat a
  `docs/arquitectura.md` (entrada **108** de l'històric).
- L'Edanna demana posar una frase informativa al peu de la web, en tres
  idiomes. Comprovada al navegador, també en mòbil (entrada **109**).
- El 22 de novembre la branca es posa al dia amb `main`: es torna a
  revisar el codi nou (continua sense galetes; s'afegeix TCGdex a la llista
  de serveis de fora) i s'obre el pull request.

**Eines usades:** Claude Code, GitHub.

**Costos:** 0 € (de subscripció a part).

**Problemes:** en provar-ho, la web sortia buida per culpa de la memòria
cau del navegador (tenia guardada una versió vella d'un fitxer); es va
arreglar forçant la recàrrega. En posar la branca al dia, tres fitxers
tenien conflictes perquè `main` havia avançat; es van resoldre mantenint
els dos canvis.

## 2026-11-29 — El treball, al dia amb la web nova, i la Part IV

**Què s'ha fet:**
- Decidit on va l'enquesta: al capítol 23, que ja era a l'índex, després
  dels capítols que ensenyen la web. Dues o tres pàgines i la resta a
  l'annex (decisió D-025).
- **Part III al dia** amb la web d'ara: 22 expansions, fora el control
  «Marcar», «Cartes que no tinc» en lloc de «Colors», el botó «Canvia
  d'expansió», i el gest del mòbil que ja no existeix. Les xifres que
  portaven data s'han deixat amb la seva data.
- **Les nou captures, refetes.** El programa que les fa ara tria el tema
  fosc i busca el preu «≈» a totes les expansions. Les dues captures
  velles de la graella es guarden per ensenyar l'abans i el després.
- **Part IV escrita** (capítols 22 a 26): què ha costat, l'enquesta, els
  límits, què ha fet la persona i les conclusions.
- Capítols 8 i 14 de la Part II: la Fase 3 consta com a feta i les proves
  amb usuaris ja no surten com a pendents.
- L'abstract, amb els resultats i la conclusió (241 paraules).
- **Annexos:** l'enquesta sencera, treta de l'Excel amb un programa, i la
  llista dels documents del projecte amb l'adreça on es poden llegir.
- El programa del Word inclou la Part IV i els annexos. El document fa 64
  pàgines amb la guia, l'índex comentat i els annexos; el cos del treball,
  unes 49.
- **Passada d'estil a la Part IV.** Reescrita amb frases més curtes i
  paraules més senzilles, perquè soni a un treball de 2n de batxillerat i
  no a un text fet per una màquina. Les dades no canvien. L'Edanna la
  repassarà.
- **Fonts d'informació** en net (`treball/fonts-informacio.md`), amb el
  format que demana l'institut i tres apartats: articles i estudis, webs
  que fa servir el projecte i documents del projecte. S'ha pogut comprovar
  la font del diccionari Collins al seu blog.
- **Vuit propostes de portada** en un Word, numerades, amb un programa nou
  (`tools/portades.py`), i una imatge amb totes vuit per triar-ne una.
- **Portada triada: la 3**, amb la web de debò a la meitat de dalt. Es fa
  una captura nova per a la portada i es comprova que els preus que s'hi
  veuen quadren amb les cartes marcades.
- **El Word final**, amb la portada 3 i sense la guia ni l'índex
  comentat (`python tools/munta_entrega.py --final`): 61 pàgines, 52
  sense els annexos.
- Entrades **110** a **113** de l'històric, decisió D-025 i repte **20**.

**Eines usades:** Claude Code, Chrome sense finestra (captures), Word (per
omplir l'índex i comptar pàgines).

**Costos:** 0 € (de subscripció a part).

**Problemes:**
- La primera tanda de captures va sortir amb la web vella: el servidor
  local servia una altra còpia del projecte (repte 20).
- Els tres buits «PER OMPLIR» de la Part IV s'han omplert al final de la
  sessió amb les respostes de l'Edanna. Falta el text exacte de les
  preguntes de l'enquesta per a l'annex.
- La Part IV ocupa vuit pàgines i se n'havien previst sis.
- La piulada de Karpathy continua sense poder-se obrir a X. Es cita a
  través de dues pàgines que la copien sencera.
- A les portades, la imatge de fons sortia desplaçada: el Word la
  col·locava respecte de la taula del text i no respecte de la pàgina. Es
  va veure en passar-les a imatge per revisar-les.

## 2026-11-30 — Dues captures tallades

**Què s'ha fet:**
- En revisar el Word, es veu que la figura 6 (la fitxa de la Galvantula)
  sortia tallada per baix: només s'hi veia la carta i mig nom.
- La causa: la captura es feia amb la fitxa mig fora de la pantalla. Ara el
  programa la posa sencera a la vista abans de fotografiar-la.
- Repassant les altres captures, l'àlbum (figura 3) també tenia la tercera
  fila tallada. Ara es fotografia l'àlbum sencer.
- Word final tornat a muntar.
- Entrada **114** de l'històric.

**Eines usades:** Claude Code, Chrome sense finestra.

**Costos:** 0 € (de subscripció a part).

**Problemes:** les captures s'havien mirat el dia abans, però no totes: la
de la fitxa no s'havia obert. Ara s'han obert les deu.
