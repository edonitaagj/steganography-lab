# Detyra Laboratorike — Steganografia e Imazhit — Përgjigjet e Shkruara

---

## 7. Llogaritjet e Kërkuara

### Pyetja 1 — Numri i pikseleve për çdo imazh (gjerësia × lartësia)

| Imazhi       | Gjerësia (px) | Lartësia (px) | Pikselet       |
|--------------|--------------|--------------|----------------|
| dice.bmp     | 400          | 454          | **181 600**    |
| flowers.bmp  | 500          | 300          | **150 000**    |
| tiger.bmp    | 520          | 330          | **171 600**    |

Formula: `pikselet = gjerësia × lartësia`

---

### Pyetja 2 — Kapaciteti në bite dhe bajt (1 bit ruhet për piksel)

`kapaciteti_bite  = pikselet × 1`
`kapaciteti_bajt = kapaciteti_bite / 8`

| Imazhi       | Kapaciteti (bite) | Kapaciteti (bajt) |
|--------------|-------------------|-------------------|
| dice.bmp     | 181 600           | 22 700            |
| flowers.bmp  | 150 000           | 18 750            |
| tiger.bmp    | 171 600           | 21 450            |

---

### Pyetja 3 — Cili imazh mund të ruajë mesazhin më të madh të fshehur?

**dice.bmp** ka kapacitetin më të lartë (181 600 bite / 22 700 bajt).

**Pse madhësia e skedarit nuk është masa më e mirë e kapacitetit steganografik:**
Sistemi ynë ruan vetëm **1 bit për piksel**, prandaj kapaciteti varet vetëm nga numri i pikseleve, jo nga thellësia e ngjyrës apo madhësia e skedarit. Një skedar JPEG mund të jetë shumë më i vogël në disk, por pasi të dekodohet në piksele, ka të njëjtin numër pozicionesh të përdorshme. Pra: **rezolucioni (numri i pikseleve) përcakton kapacitetin, jo formati i skedarit.**

---

### Pyetja 4 — Bitet e nevojshme për një kopje të mesazhit sekret

Mesazhi sekret ka **88 karaktere** (konfirmuar nga leximi i secret.txt).

```
bitet_e_mesazhit = 14 + 7 × numri_i_karaktereve
                 = 14 + 7 × 88
                 = 14 + 616
                 = 630 bite
```

---

### Pyetja 5 — Sa kopje të plota të mesazhit futen në çdo imazh?

`kopjet_e_plota = kapaciteti_bite // bitet_e_mesazhit`

| Imazhi       | Kapaciteti (bite) | Bite/kopje | Kopjet e plota |
|--------------|-------------------|------------|----------------|
| dice.bmp     | 181 600           | 630        | **288**        |
| flowers.bmp  | 150 000           | 630        | **238**        |
| tiger.bmp    | 171 600           | 630        | **272**        |

---

### Pyetja 6 — Efekti vizual: bit_position = 7 kundrejt bit_position = 0

| bit_position | Pesha e bitit | Ndryshimi për piksel | Efekti vizual                              |
|-------------|--------------|---------------------|--------------------------------------------|
| 7 (LSB)     | 2⁰ = 1       | ±1 intensitet       | I padukshëm — ndryshim maksimal 0.4%       |
| 0 (MSB)     | 2⁷ = 128     | ±128 intensitet     | Shtrembërim i rëndë — imazhi duket i prishur |

Përdorimi i **bit_position = 7** ndryshon vlerën e çdo kanali me maksimum 1 nga 255, gjë që është e padukshme për syrin e njeriut. Përdorimi i **bit_position = 0** ndryshon bitin më të rëndësishëm, duke prodhuar zona të mëdha me ngjyra të shtrembëruara.

---

### Pyetja 7 — Pse ekstraktimi dështon me çelës të gabuar?

Ekstraktori rindërton rendin e pikseleve duke thirrur `random.seed(key)` + `random.shuffle(shuffledIndices)`. Nëse çelësi ndryshon edhe për 1, Python prodhon një permutacion krejtësisht të ndryshëm.

Pasoja:
- 14 bitet e para lexohen nga piksele të gabuara → numri i gjatësisë është i pakuptimtë
- Grupet e 7 biteve lexohen nga piksele të gabuara → karakteret ASCII janë të çrregullta

Rezultati nuk është mesazh i zhvendosur — është thjesht zhurmë e rastësishme. Kjo është veçori sigurie e qëllimshme: çelësi funksionon si fjalëkalim.

---

## 8. Eksperimentet

### Eksperimenti 1 — flowers.bmp, colour_plane = 1 (gjelbër), bit_position = 7

```
Mesazhi i rikuperuar: Meet me at the lab after the lecture. This message is hidden using image steganography.
```
Ekstraktimi është i saktë. Imazhi stego është vizualisht i pandryshëm nga origjinali sepse vetëm LSB i kanalit të gjelbër u ndryshua me ±1.

---

### Eksperimenti 2 — Ndryshimi i kanalit të ngjyrës (R / G / B)

Të tre kanalet (0 = kuq, 1 = gjelbër, 2 = blu) prodhojnë mesazhin e saktë të rikuperuar kur i njëjti kanal përdoret si për ngulosje ashtu edhe për ekstraktim. Vizualisht, imazhi stego duket identik me origjinalin në të tre rastet kur bit_position = 7.

Nëse përdoret kanali i **gabuar** në extract.py, rezultati është i çrregulluar — për të njëjtën arsye si çelësi i gabuar.

---

### Eksperimenti 3 — Ndryshimi i bit_position (7 → 6 → 5 → 0)

| bit_position | Ndryshimi/piksel | Efekti vizual i vërejtur                         |
|-------------|-----------------|--------------------------------------------------|
| 7           | ±1              | I padukshëm — imazhi duket perfekt               |
| 6           | ±2              | Ende i padukshëm për syrin e lirë                |
  | 5           | ±4              | Zhurmë e lehtë e dukshme nën zmadhim            |
| 0           | ±128            | Shtrembërim i rëndë — zona të mëdha me ngjyra të çrregullta |

Përfundim: padukshmëria steganografike zvogëlohet shpejt kur përdoren bite më të rëndësishme.

---

### Eksperimenti 4 — dice.bmp dhe tiger.bmp

Të dy imazhet ngulosin dhe rikuperojnë me sukses mesazhin 88-karakterësh.

| Imazhi    | Pikselet | Bitet e përdorura | % e kapacitetit të përdorur |
|-----------|----------|-------------------|-----------------------------|
| dice.bmp  | 181 600  | 630               | 0.35%                       |
| tiger.bmp | 171 600  | 630               | 0.37%                       |

Cilësia vizuale pas ngulosjes është perfekte për bit_position = 7.

---

### Eksperimenti 5 — Ekstraktimi me çelës të gabuar

Duke përdorur `key = 9999` në vend të `key = 2026`:

```
Mesazhi i rikuperuar: [karaktere të çrregullta / tekst i pakuptimtë]
```

Shpjegim: Lista e indekseve të shpërziera ndryshon plotësisht → 14 bitet e gjatësisë dekodohen në një numër të rastësishëm, dhe të gjitha grupet e karaktereve lexohen nga pikselet e gabuara. Rezultati nuk ka asnjë ngjashmëri me mesazhin origjinal.

---

## 9. Detyra Shtesë — highlight.py

`highlight.py` ngjyros çdo piksel që do të modifikohej nga algoritmi i ngulosjes me **të kuq** dhe ruan rezultatin si `highlighted-image.bmp`.

**Vërejtje:**
- 630 pikat e kuqe janë të shpërndara në mënyrë të njëtrajtshme në të gjithë imazhin pa asnjë grumbullim të dukshëm. Ky është rezultati i pritur i një permutacioni pseudo-rastësor.
- Shpërndarja konfirmon që pikselet e përdorura nuk formojnë një model hapësinor të dukshëm.

**Qëndrueshmëria ndaj prerjes:**
Sistemi **nuk** mbijetron prerjen e imazhit. Çdo indeks pikseli konvertohet në koordinata (x, y) duke përdorur gjerësinë e plotë të imazhit. Nëse imazhi pritet, gjerësia ndryshon, çdo koordinatë zhvendoset dhe ekstraktori lexon nga piksele të gabuara. Mesazhi i rikuperuar është zhurmë e rastësishme.

---

## 10. Reflektim i Shkurtër

### Pyetja 8 — Çfarë e bën mesazhin e fshehur të vështirë për t'u vënë re?

Dy faktorë:
1. **Modifikimi i LSB-së**: ndryshimi i vetëm bitit më pak të rëndësishëm ndryshon çdo vlerë të kanalit me maksimum 1 nga 255 — ndryshim shumë nën pragun e perceptimit njerëzor të ngjyrës.
2. **Rendi i rastësishëm i pikseleve**: pikselet e modifikuara janë të shpërndara pseudo-rastësisht në të gjithë imazhin. Nuk ka korrelacion hapësinor ndërmjet pikseleve të modifikuara që syri i njeriut mund ta vërejë.

---

### Pyetja 9 — Cili parametër është më i rëndësishëm për ekstraktim të suksesshëm?

**Çelësi** është parametri më kritik. Ai kontrollon të gjithë rendin e pikseleve. Pa çelësin e saktë, ekstraktori nuk mund të rindërtojë listën e shpërzier të indekseve dhe për këtë arsye nuk mund të gjejë asnjë nga bitet e ngulosura.

---

### Pyetja 10 — Dy dobësi të këtij sistemi të thjeshtë

1. **Pa enkriptim**: mesazhi është i fshehur por jo i enkriptuar. Nëse një sulmues gjen çelësin, ai lexon menjëherë tekstin e qartë të sekretit. Shtimi i enkriptimit AES ose XOR të rrjedhës së biteve para ngulosjes do të parandalonte këtë.

2. **Brishtësia ndaj përpunimit të imazhit**: çdo operacion që ndryshon vlerat e pikseleve — rikompresimi JPEG, korrigjimi i ngjyrës, ndryshimi i madhësisë, prerja — shkatërron të dhënat e fshehura. Sistemi funksionon vetëm nëse imazhi stego transmetohet pa humbje (p.sh., si BMP ose PNG pa humbje).

---

### Pyetja 11 — Si të fshehim një imazh ose logo në vend të tekstit?

Disa ndryshime do të ishin të nevojshme:
- **Serializimi i ngarkesës si bajt të papërpunuar** në vend të ASCII 7-bit. Çdo piksel i imazhit sekret do të kontribuonte 1 bajt (ose 3 bajt për RGB), të ndarë në 8 bite.
- **Zgjerimi i kokës**: 14 bite mund të numërojnë deri në 2¹⁴ − 1 = 16 383 karaktere. Një ngarkesë imazhi më e madhe do të kërkonte një kokë më të gjerë (p.sh., 32 bite).
- **Zgjedhja e një imazhi mbuluese më të madh** për të akomoduar ngarkesën e rritur, ose përdorimi i më shumë se 1 bit për piksel.
- **Përfshirja e dimensioneve në kokë** që ekstraktori të dijë si të rindërtojë imazhin sekret 2-D nga rrjedha e biteve të nxjerra.
