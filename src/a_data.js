// KINGDOM. Reino medieval persistente. Motor por tiempo transcurrido, sin IA. Partida en ctx.state.g y copia en storage "k".
// NO cambiar en futuras versiones: las claves g/u, "hosts" ni los ids: conservan la partida. Subir SCHEMA y migrar en fix().
const SCHEMA = 1, RESTORE = null; // RESTORE: { id: "copia-1", g: {...} } recupera una copia una sola vez
const CDN = "https://cdn.jsdelivr.net/gh/jjrmanzanera/terrarium-assets@", REV = { d: "@D@", n: "@N@", s: "@S@", m: "@M@" };
const LAY = @LAY@;
const RECT = @RECT@;
const PAR = @PAR@; // parcela de cada edificio en el escenario
const WAY = "@WAY@", MEAD = "@MEAD@";
const RK = "MPAOTHBLKNCIEJRX", RN = ["Madera", "Piedra", "Alimento", "Oro", "Trigo", "Harina", "Pan", "Lana", "Tablones", "Mineral", "Carbón", "Hierro", "Útiles", "Tejidos", "Artesanía", "Lujo"];
const PRICE = [1, 1.3, 0.8, 0, 0.9, 1.3, 1.9, 1.6, 3, 2, 1.8, 5, 9, 5, 14, 34];
const STAGE = ["", "Asentamiento", "Aldea", "Villa", "Ciudad", "Reino", "Imperio"], SEASON = ["Primavera", "Verano", "Otoño", "Invierno"];
const CAT = [["Hogares", "house"], ["Producción", "factory"], ["Infraestructura", "road-horizon"], ["Comercio", "coins"], ["Cultura", "church"], ["Saber", "book-open"], ["Defensa", "shield"], ["Ornamento", "flower"]];
const PROF = { a: "Agricultores", l: "Leñadores", c: "Canteros", m: "Mineros", b: "Constructores", s: "Artesanos", k: "Comerciantes", i: "Investigadores", d: "Soldados" }, PK = Object.keys(PROF);
// id|nombre|categoría|etapa|coste|horas|oficio y plazas|efecto
const B = {}; `cabana|Casa principal|0|1|M40P20|1||Hogar del fundador
casasA|Cabañas|0|1|M35P8|.7||Techo para familias
casasM|Casas de madera|0|2|M90P30K20|3||Barrio de artesanos
casasP|Casas de piedra|0|3|M120P220K60|8||Barrio próspero
lenador|Leñadores|1|1|M18|.3|l2+2|Talan madera
huerto|Huerto|1|1|M22|.3|a2+1|Verduras y fruta
cantera|Cantera|1|1|M30|.6|c2+1|Extrae piedra
granja|Granja|1|2|M70P20|2|a3+2|Cultiva trigo
molino|Molino|1|2|M80P60|3|s1+1|Trigo en harina
panaderia|Panadería|1|2|M60P50O10|3|s1+1|Harina en pan
establo|Establo|1|2|M70P15A30|2|a2+1|Lana y alimento
carpinteria|Carpintería|1|2|M60P25|2|s2+1|Madera en tablones
mina|Mina|1|2|M90P40O10|4|m2+2|Mineral y carbón
fundicion|Fundición|1|2|M80P110O20|5|s1+1|Mineral y carbón en hierro
herreria|Herrería|1|2|M60P70O15|4|s1+1|Hierro y madera en útiles
telar|Taller textil|1|3|M120P90K30O30|6|s2+1|Lana en tejidos
taller|Taller artesanal|1|3|M120P110K40E4O40|7|s2+1|Crea artesanía
gremios|Casa de gremios|1|4|M280P300K140E20O200|15|s2+1|Artesanía en lujo
pozo|Pozo|2|1|M10P20|.5||Agua: prosperidad
almacen|Almacén|2|1|M50P20|.8||Más capacidad
camino|Caminos|2|2|M20P60|2||Producción +4 % por nivel
puente|Puente|2|3|M160P60K50|8||Une la orilla: comercio
acueducto|Acueducto|2|4|P700M150I40O150|20||Agua: población y salud
mercado|Mercado|3|3|M150P80K40|6|k2+2|Oro y mejores precios
posada|Posada|3|3|M140P90K40O20|6|k1+1|Viajeros y reputación
puerto|Puerto|3|5|M900P500K250I60O400|36|k3+2|Comercio por el río
embajada|Embajada|3|5|P900K200J60O600|30||Permite alianzas
iglesia|Iglesia|4|3|M120P240K40O40|9|i1+1|Prosperidad y escribas
ayuntamiento|Ayuntamiento|4|3|M180P260K70O60|10||Impuestos y doctrina
plaza|Plaza|4|4|P420O120|9||Vida pública
hospital|Hospital|4|4|M260P420K120J30O150|16||Salud y crecimiento
catedral|Catedral|4|5|P2600K500I120O900|60||Fe y prestigio
palacio|Palacio|4|5|P2000K450J120R60O1200|50||Corte y nobleza
biblioteca|Biblioteca|5|4|M300P380K140O160|15|i2+2|Acelera la ciencia
academia|Academia|5|5|P1400K300R40O800|40|i4+2|Ciencia avanzada
muralla|Muralla|6|3|M220P60|8||Seguridad
torres|Torres|6|4|P600K80I30O100|16||Vigilan la muralla
cuartel|Cuartel|6|4|M240P320K90E20O120|14|d4+4|Forma soldados
castillo|Castillo|6|5|P2400K400I150O900|56||Sede del poder
jardines|Jardines|7|4|M60P160O140|8||Belleza
monumento|Monumento|7|6|P3200I200R120O2500|70||Gloria del Imperio
maravilla|Gran Faro|7|6|P4200K900I300X60O3500|96||Maravilla única`.split("\n").forEach(l => { const [id, n, c, s, k, h, j, e] = l.split("|"); const z = [0, 1, 1.2, 1.75, 2.9, 3.4, 3.8][+s], q = cost(k); for (const r in q) q[r] = Math.round(q[r] * z); B[id] = { n, c: +c, s: +s, k: q, h: +h * [0, 1.2, 1.3, 1.6, 2.4, 2.6, 2.8][+s], j: j && j[0], j0: +j[1] || 0, j1: +j[3] || 0, e }; });
const BK = Object.keys(B), NEED = { 2: "lenador huerto pozo cantera almacen casasA", 3: "granja molino panaderia establo carpinteria herreria casasM camino", 4: "mercado iglesia ayuntamiento posada casasP taller:2 camino:2 puente", 5: "muralla:3 biblioteca:2 gremios:2 plaza:2 hospital:2 mercado:3 casasP:3 camino:3", 6: "castillo:2 catedral:2 academia:2 palacio:2 muralla:4" };
const NPOP = [0, 0, 8, 26, 62, 130, 190], HOME = { cabana: [0, 4, 6, 9, 13, 18], casasA: [0, 4, 7, 11, 16, 22], casasM: [0, 10, 16, 24, 34, 46], casasP: [0, 24, 40, 60, 85, 115], palacio: [0, 10, 20, 30, 40, 50], acueducto: [0, 8, 14, 20, 28, 36] };
const CAP = [200, 420, 900, 2200, 6000, 15000], PROS = { pozo: 4, camino: 1.5, iglesia: 3, posada: 2, plaza: 3, hospital: 2.5, jardines: 2.5, catedral: 3, palacio: 2, acueducto: 2, monumento: 2, maravilla: 3 }, SEC = { muralla: 9, torres: 6, castillo: 9, cuartel: 3 };
// recetas por trabajador y hora: [entradas, salidas]
const REC = {}; "lenador||M2.9 huerto||A2.3 cantera||P1.9 granja||T2.6 establo||A.9L.7 mina||N1.1C1 molino|T3|H2.7 panaderia|H2.4M.2|B2.6 carpinteria|M2.2|K1.2 fundicion|N1.2C.8|I.8 herreria|I.5M.5|E.4 telar|L1|J.7 taller|J.3E.08K.4|R.5 gremios|R.4I.15|X.2 mercado||O1.3 posada||O.9 puerto||O3".split(" ").forEach(l => { const [i, a, b] = l.split("|"); REC[i] = [cost(a), cost(b)]; });
const RKEYS = Object.keys(REC);
// id|rama|nombre|etapa|coste|horas|efecto
const TEC = "rot|0|Rotación de cultivos|2|A60O15|6|Granja y huerto +20 %;reg|0|Regadío|3|P150O60|14|Sin merma por calor, +10 %;ara|0|Arado mejorado|4|I40O150|26|Granja +30 %;con|0|Conservación|4|M200P200O150|30|Alimento: +50 % de espacio;cpa|1|Carpintería avanzada|2|M80O20|8|Tablones +30 %, leña +10 %;met|1|Metalurgia|3|C60N60O70|16|Mina y fundición +30 %;hhi|1|Herramientas de hierro|4|E25O160|28|Los útiles rinden el doble;ing|1|Ingeniería|4|K120I40O220|36|Obras 25 % más rápidas. Acueducto;mon|2|Moneda|2|O30P40|7|Impuestos +25 %;cnt|2|Contabilidad|3|O90|15|Mejores precios;car|2|Caravanas|3|M120J20O90|18|Permite rutas comerciales;rut|2|Rutas lejanas|5|K200J80O500|44|Una ruta más. Puerto;esc|3|Escritura|2|M40O20|8|Investigación +15 %;edu|3|Educación|4|M150O200|30|Investigación +25 %. Academia;arq|3|Arquitectura|4|P400O250|38|Obras 10 % más baratas. Catedral;med|3|Medicina|4|A300O180|32|La población crece +40 %;frt|4|Fortificaciones|3|P200O60|16|Muralla +50 %. Torres;fle|4|Arquería|4|M250O150|24|Fuerza +25 %;cab|4|Caballería|5|A500I80O400|42|Fuerza +35 %;tac|4|Tácticas|5|O600E40|46|Fuerza +30 %".split(";").map(l => { const [id, b, n, s, k, h, e] = l.split("|"); return { id, b: +b, n, s: +s, k: cost(k), h: +h, e }; });
const BTEC = { acueducto: "ing", catedral: "arq", academia: "edu", puerto: "rut", torres: "frt" };
const POL = [["Equilibrio", {}], ["Crecimiento", { b: 1.7, l: 1.3, c: 1.3 }], ["Industria", { s: 1.9, m: 1.8 }], ["Comercio", { k: 2.4, s: 1.3 }], ["Saber", { i: 2.8 }], ["Defensa", { d: 5, c: 1.4 }]];
const DOC = [["Sin doctrina", ""], ["Agraria", "Cultivos +20 %"], ["Industrial", "Talleres +20 %"], ["Mercantil", "Oro +25 %"], ["Erudita", "Ciencia +30 %"], ["Militar", "Fuerza y seguridad +25 %"]];
const TAX = ["Bajos", "Medios", "Altos"], LAND = { fertil: ["Tierra fértil", "A9", "plant"], mina: ["Veta de hierro", "N3C2", "hammer"], bosque: ["Bosque antiguo", "M9", "tree"], cantera: ["Canteras blancas", "P8", "mountains"], ruinas: ["Ruinas", "O2", "columns"], tesoro: ["Tesoro oculto", "O3", "treasure-chest"], aldea: ["Aldea aislada", "A4L2", "house"], mercader: ["Paso de mercaderes", "O4", "coins"], puerto: ["Cala navegable", "O5", "anchor"], reino: ["Reino vecino", "O2", "castle-turret"], lugar: ["Lugar sagrado", "O2", "star"], reino2: ["Corte lejana", "O3", "castle-turret"] };
const PLACE = "Valdehoz Peñalara Fuenclara Robledal Montenegro Riofrío Altamira Bruma Castrofuerte Lagunar Espinar Tormes Cumbrales Almenara Vado".split(" "), KNAME = "Valdoria Castelmar Rocafría Aldamar Montclar Brisval Torrealba Navarén".split(" "), RELIC = "Cáliz de los fundadores;Corona de hierro;Tapiz del río;Espada mellada;Códice iluminado;Campana hundida;Anillo del exilio;Mapa de estrellas".split(";");
const NB = [["Osmar", "k", "J", "I", "#7A2E3A", "#E3B45A"], ["Lirien", "i", "R", "T", "#2F5C8A", "#EDE6D2"], ["Kaldur", "d", "N", "B", "#33363F", "#C24A36"], ["Vessia", "k", "X", "K", "#2F7A6B", "#F0D58A"], ["Tornhal", "a", "A", "E", "#5C7A2E", "#EDE6D2"], ["Aurenne", "i", "X", "R", "#6A4A8C", "#E3B45A"]], CHAR = { k: "mercantil", i: "erudito", d: "belicoso", a: "campesino" };
function cost(s) { const o = {}; for (const m of (s || "").matchAll(/([A-Z])([\d.]+)/g)) o[RK.indexOf(m[1])] = +m[2]; return o; }
