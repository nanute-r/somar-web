// Coordenadas x,z en puntos de la planta baja orientada de docs/planos/.
// Los PDF recortan los linderos. Se prolongan con img/planN-14.jpg (1600 px),
// registrando las esquinas de los pavimentos y patios de luz. No son deslindes.
// plot y paths cierran polígonos. walls, hedges y shrubs son polilíneas abiertas.
// Las copas de la lámina sitúan la vegetación. Las especies son orientativas,
// según los exteriores del dossier. Los porches y las piscinas ya están en N.js.
export const land = {
 '4': {
  // PDF p. 2. En plan4-14 los bordes x=705/1200 corresponden a 50/617.
  // La esquina sur del aparcamiento se obtiene prolongando sus dos lados.
  plot:[-442,760, -7,336, -7,91, 920,91, 931,248, 945,508, 220,508, -226,945],
  paths:[
   // Calle Ágata, aparcamiento y sendero diagonal hasta el porche (r4-004).
   [-442,760, -184,514, -158,536, -114,575, 24,694, -226,945],
   [-158,536, 50,340, 50,400, -114,575],
   [50,148, 617,148, 617,176, 358,176, 358,184, 86,184, 86,254,
    114,254, 114,262, 77,262, 77,347, 114,347, 114,414, 560,414,
    560,247, 617,247, 617,451, 50,451]
  ],
  // Muro hacia el golf y medianeras vegetales de r4-000, r4-002 y r4-014.
  walls:[[918,92, 929,248, 943,506]],
  hedges:[
   [-431,764, 6,341, 6,104, 900,104],
   [924,495, 215,495, -226,927]
  ],
  palms:[[693,123,8.35],[799,117,9.4],[777,417,6.7],[878,442,7.6]],
  trees:[[739,119],[883,189,2.36],[832,360],[31,544],[31,608]],
  shrubs:[[2,523, 20,554, 14,597, -4,618],[755,439, 788,449, 822,438]]
 },
 '5': {
  // PDF pp. 1–2. En plan5-14 los bordes x=333/890 corresponden a 194/726.
  // Calle Somontano al norte de la lámina. Accesos a escalera y garaje libres.
  plot:[159,110, 198,109, 244,108, 465,110, 720,121, 847,131, 1059,153, 1055,239,
        1086,623, 159,623],
  paths:[
   // Tres tramos de peldaños en z=197–228, 293–325 y 373–405.
   [198,109, 244,108, 244,405, 198,405],
   [244,108, 465,110, 465,197, 244,197],
   [244,197, 799,197, 799,287, 783,287, 783,212, 490,212, 490,201,
    245,201, 245,333, 251,333, 251,397, 280,397, 280,455, 198,455, 198,405, 244,405],
   [194,502, 244,502, 244,455, 251,455, 251,530, 633,530, 633,401,
    678,401, 678,283, 726,283, 726,410, 683,410, 683,474, 726,474,
    726,566, 194,566]
  ],
  // Mampostería hacia la calle (r5-002) y el golf. Setos de r5-000 y r5-014.
  walls:[[159,112, 197,111],[466,112, 720,123, 847,133, 1057,155, 1053,239, 1084,621]],
  hedges:[[172,127, 172,610, 1066,610],[1070,600, 1045,294]],
  // Olivo entre la piscina y la calle (r5-002), arriate de fachada (r5-004).
  palms:[[924,516,7.5],[874,568,6.4]],
  trees:[[892,171,2.65],[976,215,2.35],[499,145],[1019,366],[1026,413],[972,573],[707,443,2.35],[212,476]],
  shrubs:[[685,425, 714,426, 717,460, 690,464],[974,555, 939,561, 902,550]]
 },
 '8': {
  // PDF p. 1 del 21-10-2026. Prevalece sobre plan8-14 en la piscina y las
  // alineaciones visibles de Ágata (419,91) y Somontano (726,458).
  plot:[71,-116, 187,-49, 309,26, 340,47, 419,91, 525,147, 615,195, 742,254,
        940,348, 960,359, 963,372, 951,385, 726,458, 567,500, 212,580, 71,604],
  paths:[
   // Aparcamiento y acceso desde Ágata (r8-004), paso de servicio y solado.
   [71,-116, 187,-49, 309,26, 340,47, 376,68, 376,108, 159,108, 159,149, 71,149],
   [159,108, 376,108, 376,230, 543,230, 543,312, 525,312, 525,263,
    516,263, 516,255, 350,255, 350,149, 266,149, 266,193, 258,193, 258,116, 159,116],
   [126,149, 159,149, 159,382, 226,382, 226,459, 434,459, 434,446,
    525,446, 525,383, 543,383, 543,467, 126,467]
  ],
  // Zócalo de piedra en Somontano (r8-002 y r8-014), setos de r8-000/004.
  walls:[[73,602, 212,578, 567,498, 726,456, 949,383, 961,371, 958,360],
         [189,-45, 308,28],[341,50, 418,93, 524,149, 614,197, 741,256, 939,350, 958,360]],
  hedges:[[84,154, 84,581],[393,91, 521,161, 610,208, 736,267, 921,354]],
  palms:[[93,530,7.8],[190,549,6.0]],
  trees:[[429,144],[653,242],[837,354],[767,384],[207,513]],
  // Ciprés junto a la coronación y macizos bajos a ambos lados en r8-002.
  cypress:[[584,432]],
  shrubs:[[562,434, 586,441, 603,429],[561,277, 595,281],[661,453, 711,438],[410,154, 437,164]]
 }
};
