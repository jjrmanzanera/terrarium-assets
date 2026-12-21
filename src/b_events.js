// SUCESOS: [id, etapa mín, máx, peso, condición, título, texto, [[opción, efectos, desenlace]...]]
// condición: s0-3 estación, +marca, -marca, =edificio. Efectos: recurso±n, pr prosperidad, re reputación, po población, r0-5 relación, f:marca, x reliquia
let PACK = []; // el resto llega de ev.json (mismo commit que el arte) y se guarda en storage
const EV = [
["mercader", 1, 6, 3, "", "Mercader extranjero", "Un mercader de acento extraño abre su carro ante tu puerta.", [["Comprar grano", "O-12 A+70", "El granero se llena."], ["Venderle leña", "M-50 O+22", "Se marcha satisfecho."], ["Oír sus historias", "re+4", "Hablará bien de vosotros."]]],
["cosecha", 2, 6, 5, "s2", "Fiesta de la cosecha", "Los vecinos piden celebrar el fin de la siega.", [["Gran banquete", "A-60 pr+9 re+3", "Se bailó hasta el alba."], ["Guardar para el invierno", "A+40 pr-2", "Prudencia, y algún gruñido."]]],
["ilustre", 3, 6, 2, "", "Visitante ilustre", "Una dama de la corte vecina pasa la noche en la villa.", [["Agasajarla", "O-40 re+9 r1+8", "Escribirá a su rey."], ["Trato sencillo", "re+2", "Agradece la honestidad."]]],
["tormenta", 1, 6, 3, "", "Tormenta en el valle", "El viento arranca tejas y tumba árboles.", [["Reparar entre todos", "M-25 pr+4", "La comunidad se une."], ["Aprovechar los troncos", "M+45 pr-3", "Leña abundante, casas frías."]]],
["frio", 1, 6, 6, "s3", "Invierno crudo", "El río amanece helado y los niños tosen.", [["Repartir leña", "M-40 pr+6", "Nadie pasó frío."], ["Abrir los graneros", "A-45 po+1", "Llegan familias buscando refugio."], ["Resistir", "pr-5", "Fueron semanas largas."]]],
["buena", 1, 6, 4, "s1", "Espigas de oro", "El campo da más de lo previsto y falta gente para segar.", [["Pagar jornaleros", "O-15 T+80 A+40", "Nada se pierde."], ["Segar lo que se pueda", "A+35", "Suficiente."]]],
["perdida", 2, 5, 2, "-huellas", "Caravana perdida", "Una caravana no llegó a su destino. Hay huellas hacia el bosque.", [["Seguir las huellas", "A-20 f:huellas", "Encontráis un campamento vacío."], ["Avisar a los vecinos", "re+4 r0+5", "Agradecen el aviso."]]],
["perdida2", 2, 6, 9, "+huellas -rescate", "El campamento vacío", "Los rastros llevan a mercaderes hambrientos y un cofre sellado.", [["Rescatarlos", "A-40 re+9 r0+12 f:rescate", "Osmar no lo olvidará."], ["Quedarse el cofre", "O+90 re-9 r0-14 f:rescate", "El oro pesa en la conciencia."]]],
["boda", 2, 6, 2, "s0", "Bodas de primavera", "Tres parejas se casan el mismo día.", [["Regalar una casa", "M-40 K-8 po+2 pr+4", "Pronto habrá niños."], ["Bendecirlas", "pr+3", "Flores en cada puerta."]]],
["lobos", 1, 3, 3, "s3", "Lobos en la linde", "Aúllan cerca del ganado.", [["Encender hogueras", "M-20", "No se acercan más."], ["Organizar batida", "A+30 pr-1", "Vuelven con carne y pieles."]]],
["pozoseco", 1, 5, 3, "s1", "Pozo casi seco", "El calor aprieta y el agua baja turbia.", [["Cavar más hondo", "P-25 pr+4", "Agua fresca otra vez."], ["Racionar", "pr-3", "Sed, pero sin gasto."]]],
["refugiados", 2, 6, 2, "", "Familias en camino", "Huyen de una inundación río arriba.", [["Acogerlas", "A-40 po+4 re+5", "Manos nuevas y agradecidas."], ["Dar víveres", "A-20 re+3", "Siguen su viaje."], ["Cerrar la puerta", "re-6", "El valle lo recordará."]]],
["juglar", 1, 6, 3, "", "Juglares", "Traen laúdes y noticias de todos los reinos.", [["Pagarles", "O-10 pr+6", "Las canciones se quedan."], ["Pedir noticias", "re+3 r2+4", "Kaldur mira hacia el valle."]]],
["torneo", 4, 6, 2, "", "Gran torneo", "Caballeros de seis reinos quieren justar en tus prados.", [["Celebrarlo", "O-120 re+12 pr+6 r2+8", "Se hablará de ello años."], ["Solo feria", "O+60 pr+3", "Puestos y buñuelos."]]],
["cometa", 1, 6, 0.4, "-cometa", "La estrella errante", "Una luz con cola cruza el cielo tres noches.", [["Buen augurio", "pr+10 f:cometa", "El pueblo sonríe."], ["Anotar su paso", "x f:cometa", "Un mapa del cielo para la historia."]]],
["heredero", 5, 6, 3, "", "Los hijos del trono", "Hay que elegir quién aprenderá a gobernar.", [["La estratega", "f:h_i", "Pasa las noches entre libros."], ["El constructor", "f:h_b", "Conoce cada piedra."], ["La mercader", "f:h_k", "Habla seis lenguas."]]]
];
const evs = () => EV.concat(PACK), evOf = g => g.ev ? evs().find(e => e[0] === g.ev) : null;
