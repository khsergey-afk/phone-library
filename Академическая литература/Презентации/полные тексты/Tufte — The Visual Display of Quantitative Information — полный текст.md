---
тип: полный текст
область: Презентации
конспект: "[[Презентации/конспекты/Tufte — The Visual Display of Quantitative Information]]"
оригинал: "[[Академическая литература/Презентации/оригиналы/tufte_visual_display_2001.pdf]]"
извлечение: распознанный текст (скан)
язык: en
лицензия: "платная книга или статья; личный экземпляр владельца"
статус_лицензии: "текст для личного пользования; за пределы библиотеки не выносить"
версия: "машинное извлечение 21.11.2026; не вычитка"
---

# Tufte — The Visual Display of Quantitative Information — полный текст

> [!warning] Это машинное извлечение, а не вычитка
> Текст получен автоматически. В сканах возможны ошибки распознавания, в старых изданиях — склейки строк.
> Цитировать следует по PDF [[Академическая литература/Презентации/оригиналы/tufte_visual_display_2001.pdf]]; сжатый разбор — [[Презентации/конспекты/Tufte — The Visual Display of Quantitative Information]].
> 



## стр. 1

Edward R. Tufte
The Visual Display
of Quantitative Information
SECOND EDITION
Graphics Press : Cheshire, Connecticut


## стр. 2

Copyright  2001 by Edward Rolf Tufte
PUBLISHED BY GRAPHICS PRESS LLC
POST OFFICE BOX 430, CHESHIRE, CONNECTICUT 06410
All rights to illustrations and text reserved by Edward Rolf Tufte. This work may not be copied, reproduced, or translated in whole or in
part without written permission of the publisher, except for brief excerpts in connection with reviews or scholarly analysis. Use with any form
of information storage and retrieval, electronic adaptation or whatever, computer software, or by similar or dissimilar methods now known
or developed in the future is also strictly forbidden without written permission of the publisher. A number ofillustrations are reproduced by
permission; those copyright-holders are credited on page 197.
Printed in the United States of America
Second edition, fifth printing, August 2007


## стр. 3

Contents
PART I GRAPHICAL PRACTICE
Graphical Excellence
13
Graphical Integrity
53
Sources of Graphical Integrity and Sophistication
79
PART I THEORY OF DATA GRAPHICS
Data-Ink and Graphical Redesign
91
Chartjunk: Vibrations, Grids, and Ducks
107
Data-Ink Maximization and Graphical Design
123
Multifunctioning Graphical Elements
139
Data Density and Small Multiples
161
Aesthetics and Technique in Data Graphical Design
177
Epilogue: Designs for the Display of Information
191


## стр. 4

For my parents
Edward E. Tufte and Virginia James Tufte
To the memory of
John W. Tukey (1915-2000)


## стр. 5

Introduction to the Second Edition
This new edition provides high-resolution color reproductions of
the many graphics of William Playfair, adds color to other images
where appropriate, and includes all the changes and corrections
accumulated during the 17 printings of the first edition.
This book began in 1975 when Dean Donald Stokes of Princeton's
Woodrow Wilson School asked me to teach statistics to a dozen
journalists who were visiting that year to learn some economics.
I annotated a collection of readings, with a long section on
statistical graphics. The literature here was thin, too often grimly
devoted to explaining use of the ruling pen and to promulgating
'graphic standards" indifferent to the nature of visual evidence and
quantitative reasoning. Soon I wrote up some ideas. Then John
Tukey, the phenomenal Princeton statistician, suggested that we
give a series of joint seminars. Since the mid-196os, Tukey had
opened up the field, as his brilliant technical contributions made
it clear that the study of statistical graphics was intellectually
respectable and not just about pie charts and ruling pens.
After moving to Yale University, I finished the manuscript in
1982. A publisher was interested but planned to print only 2,000
copies and to charge a very high price, contrary to my hopes for
a wide readership. I also sought to design the book so as to make
it self-exemplifying-that is, the physical object itself would refect
the intellectual principles advanced in the book. Publishers seemed
appalled at the prospect that an author might govern design.
Consequently I investigated self-publishing. This required a first-
rate book designer, a lot of money (at least for a young professor),
and a large garage. I found Howard Gralla who had designed
many museum catalogs with great care and craft. He was willing to
work closely with this difficult author who was filled with all sorts
of opinions about design and typography. We spent the summer in


## стр. 6

his studio laying out the book, page by page. We were able to
integrate graphics right into the text, sometimes into the middle
of a sentence, eliminating the usual separation of text and image-
one of the ideas Visual Display advocated. To finance the book
I took out another mortgage on my home. The bank officer said
this was the second most unusual loan that she had ever made; first
place belonged to a loan to a circus to buy an elephant!
My view on self-publishing was to go all out, to make the best
and most elegant and wonderful book possible, without compromise.
Otherwise, why do it?
Most of all, the book, as a thing in itself, gave to me fresh new
eyes for the intellectual and aesthetic joy of visual evidence, visual
reasoning, and visual understanding.
January2001
Cheshire, Connecticut


## стр. 7

Introduction
Data graphics visually display measured quantities by means of
the combined use of points, lines, a coordinate system, numbers,
symbols, words, shading, and color.
The use of abstract, non-representational pictures to show numbers
is a surprisingly recent invention, perhaps because of the diversity
of skills required-the visual-artistic, empirical-statistical, and
mathematical. It was not until 1750-18oo that statistical graphics-
length and area to show quantity, time-series, scatterplots, and
multivariate displays-were invented, long after such triumphs of
mathematical ingenuity as logarithms, Cartesian coordinates, the
calculus, and the basics of probability theory. The remarkable
William Playfair (1759-1823) developed or improved upon nearly
all the fundamental graphical designs, seeking to replace conven-
tional tables of numbers with the systematic visual representations
of his “linear arithmetic."
Modern data graphics can do much more than simply substitute
for small statistical tables. At their best, graphics are instruments
for reasoning about quantitative information. Often the most effec-
tive way to describe, explore, and summarize a set of numbers--
even a very large set-is to look at pictures of those numbers.
Furthermore, of all methods for analyzing and communicating
statistical information, well-designed data graphics are usually the
simplest and at the same time the most powerful.
The first part of this book reviews the graphical practice of the
two centuries since Playfair. The reader will, I hope, rejoice in the
graphical glories shown in Chapter 1 and then condemn the lapses
and lost opportunities exhibited in Chapter 2. Chapter 3, on graph-
ical integrity and sophistication, seeks to account for these differ-
ences in quality of graphical design.


## стр. 8

The second part of the book provides a language for discussing
graphics and a practical theory of data graphics. Applying to most
visual displays of quantitative information, the theory leads to
changes and improvements in design, suggests why some graphics
The emphasis is on maximizing principles, empirical measures of
graphical performance, and the sequential improvement of graphics
through revision and editing. Insights into graphical design are to
be gained, I believe, from theories of what makes for excellence
in art, architecture, and prose.
This is a book about the design of statistical graphics and, as such,
it is concerned both with design and with statistics. But it is also
about how to communicate information through the simultaneous
presentation of words, numbers, and pictures. The design of statis-
tical graphics is a universal matter--like mathematics--and is not
tied to the unique features of a particular language. The descriptive
concepts (a vocabulary for graphics) and the principles advanced
apply to most designs. I have at times provided evidence about the
scope of these ideas, by showing how frequently a principle applies
to (a random sample of) news and scientific graphics.
Each year, the world over, somewhere between goo billion
(9X1011) and 2 trillion (2X 1012) images of statistical graphics are
printed. The principles of this book apply to most of those graphics.
Some of the suggested changes are small, but others are substantial,
with consequences for hundreds of billions of printed pages.
But I hope also that the book has consequences for the viewers and
makers of those images-that they will never view or create statis-
tical graphics the same way again. That is in part because we are
about to see, collected here, so many wonderful drawings, those
of Playfair, of Minard, of Marey, and, nowadays, of the computer.
Most of all, then, this book is a celebration of data graphics.


## стр. 9

PART I
Graphical Practice


## стр. 10

Graphical Excellence
Excellence in statistical graphics consists of complex ideas
communicated with clarity, precision, and efficiency. Graphical
displays should
• show the data
: induce the viewer to think about the substance rather than about
methodology, graphic design, the technology of graphic pro-
duction, or something else
: avoid distorting what the data have to say
: present many numbers in a small space
 make large data sets coherent
: encourage the eye to compare different pieces of data
: reveal the data at several levels of detail, from a broad overview
to the fine structure
: serve a reasonably clear purpose: description, exploration,
tabulation, or decoration
. be closely integrated with the statistical and verbal descriptions
of a data set.
Graphics reveal data. Indeed graphics can be more precise and
revealing than conventional statistical computations. Consider
Anscombe's quartet: all four of these data sets are described by
exactly the same linear model (at least until the residuals are ex-
amined).
IV
10.0
8.04
10.0
9.14
7.46
10.0
8.0
6.58
N = 11
6.95
8.0
8.0
8.14
8.0
6.77
5.76
mean of X's = 9.0
13.0
13.0
12.74
8.0
7.58
8.74
13.0
7.71
mean of Y's=7.5
8.81
9.0
9.0
8.77
9.0
7.11
8.0
8.84
equation of regression line: Y= 3+0.5X
11.0
9.26
7.81
8.33
11.0
11.0
8.0
8.47
standarderrorofestimateofslope=0.118
14.0
9.96
8.10
14.0
8.84
14.0
8.0
7.04
t = 4.24
6.0
6.0
6.0
7.24
6.13
6.08
8.0
5.25
sum of squares X - X = 110.0
4.0
4.0
4.26
3.10
4.0
5.39
19.0
12.50
regression sum of squares = 27.50
12.0
10.84
12.0
8.15
9.13
12.0
8.0
5.56
residual sum of squares of Y = 13.75
7.0
4.82
7.0
7.26
7.0
6.42
8.0
7.91
correlation coefficient = .82
5.0
5.68
4.74
5.0
5.73
5.0
8.0
6.89
r2 = .67


## стр. 11

14
GRAPHICALPRACTICE
And yet how they differ, as the graphical display of the data
F. J. Anscombe, “Graphs in Statistical
makes vividly clear:
Analysis, American Statistician, 27
(February 1973), 17-21.
10 
10
20
IV
And likewise a graphic easily reveals point A, a wildshot obser-
vation that will dominate standard statistical calculations. Note that
point A hides in the marginal distribution but shows up as clearly
exceptional in the bivariate scatter.
Stephen S. Brier and Stephen E. Fien-
berg, “Recent Econometric Modelling
of Crime and Punishment: Support for
the Deterrence Hypothesis?"in Stephen
E. Fienberg and Albert J. Reiss, Jr., eds.,
Indicators of Crime and Criminal Justice:
Quantitative Studies (Washington, D.C.,
1980), p.89.


## стр. 12

GRAPHICALEXCELLENCE
15
Of course, statistical graphics, just like statistical calculations, are
Edward R. Dewey and Edwin F.Dakin,
only as good as what goes into them. An ill-specified or prepos-
Cycles:The Science of Prediction (New
York, 1947), p. 144.
terous model or a puny data set cannot be rescued by a graphic
(or by calculation), no matter how clever or fancy. A silly theory
means a silly graphic:
700
New York
650
.012
NewYork Stock Prices
600
.010
Calories per sq. cm. per minute
550
-.008
-168
Solar Radiation
500
.006
-164
450
.004
400
.002
London Stock Prices
350
Normal
152
+.002
-148
Jan.
Feb.Mar.Apr.
MayJune
JulyAug.Sept.Oct.Nov.Dec.
SOLAR RADIATION AND STOCK PRICES
A. New York stock prices (Barron's average).B. Solar Radiation, inverted
and C. London stock prices, all by months, 1g29 (after Garcia-Mata and
Shaffner).
Let us turn to the practice of graphical excellence, the efficient
communication of complex quantitative ideas. Excellence, nearly
always of a multivariate sort, is illustrated here for fundamental
graphical designs: data maps, time-series, space-time narrative
designs, and relational graphics. These examples serve several
purposes, providing a set of high-quality graphics that can be
discussed (and sometimes even redrawn) in constructing a theory
of data graphics, helping to demonstrate a descriptive terminology,
and telling in brief about the history of graphical development.
Most of all, we will be able to see just how good statistical
graphics can be.


## стр. 13

16 GRAPHICAL PRACTICE
Data Maps
These six maps report the age-adjusted death rate from various
1Each county's rate is located in two
types of cancer for the 3,os6 counties of the United States. Each
dimensions and, further, at least four
numbers would be necessary to recon-
map portrays some 21,ooo numbers.1 Only a picture can carry such
struct the size and shape of each county.
a volume of data in such a small space. Furthermore, all that data,
This yields 7X 3,os6 entries in a data
thanks to the graphic, can be thought about in many different
matrix sufficient to reproduce a map.
ways at many different levels of analysis-ranging from the con-
templation of general overall patterns to the detection of very
fine county-by-county detail. To take just a few examples, look
at the
. high death rates from cancer in the northeast part of the country
In highest decile,
statistically significant
and around the Great Lakes
Significantly high, but
. low rates in an east-west band across the middle of the country
not in highest decile
. higher rates for men than for women in the south, particularly
In highest decile, but not
Louisiana (cancers probably caused by occupational exposure,
statistically significant
from working with asbestos in shipyards)
Not significantly different
from U.S. as a whole
: unusual hot spots, including northern Minnesota and a few
counties in Iowa and Nebraska along the Missouri River
Significantlylowerthan
U.S. as a whole
• differences in types of cancer by region (for example, the high
rates of stomach cancer in the north-central part of the country
-probably the result of the consumption of smoked fish by
Scandinavians)
: rates in areas where you have lived.
The maps provide many leads into the causes-and avoidance-
of cancer. For example, the authors report:
In certain situations . . . the unusual experience of a county
warrants further investigation. For example, Salem County,
2Robert Hoover, Thomas J. Mason,
New Jersey, leads the nation in bladder cancer mortality
Frank W. McKay, and Joseph F. Frau-
among white men. We attribute this excess risk to occupational
meni, Jr., "Cancer by County: New
Resource for Etiologic Clues," Science,
exposures, since about 25 percent of the employed persons in
189 (September 19, 1975), 1006.
this county work in the chemical industry, particularly the
manufacturing of organic chemicals, which may cause bladder
tumors. After the finding was communicated to New Jersey
Maps from Atlas of Cancer Mortality for
U.S. Counties: 195o-1969, by Thomas J.
health officials, a company in the area reported that at least 330
Mason, Frank W. McKay, Robert
workers in a single plant had developed bladder cancer during
Hoover, William J. Blot, and Joseph F.
the last so years. It is urgent that surveys of cancer risk and
Fraumeni,Jr.(Washington,D.C.:Public
programs in cancer control be initiated among workers and
Health Service, National Institutes of
Health, 197s). The six maps shown here
former workers in this area.2
were redesigned and redrawn by
Lawrence Fahey and Edward Tufte.


## стр. 14

All types of cancer, white females;
age-adjusted rate by county, 1950-1969
All types of cancer, white males;
age-adjusted rate by county, 1950-1969


## стр. 15

Trachea, bronchus, and lung cancer;
white females; age-adjusted rate
by county, 195o-1969
Trachea, bronchus, and lung cancer;
white males; age-adjusted rate
by county, 1950-1969


## стр. 16

Stomach cancer, white females;
age-adjusted rate by county, 1950-1969
Stomach cancer, white males;
age-adjusted rate by county, 1950-1969


## стр. 17

20
GRAPHICALPRACTICE
The maps repay careful study. Notice how quickly and naturally
our attention has been directed toward exploring the substantive
content of the data rather than toward questions of methodology
and technique. Nonetheless the maps do have their flaws. They
wrongly equate the visual importance of each county with its
geographic area rather than with the number of people living in
the county (or the number of cancer deaths). Our visual impres-
sion of the data is entangled with the circumstance of geographic
boundaries, shapes, and areas--the chronic problem aflicting shaded-
.'sde oed, to der o, ons jo susisap eore-
A further shortcoming, a defect of data rather than graphical
composition, is that the maps are founded on a suspect data source,
death certificate reports on the cause of death. These reports fall
under the infuence of diagnostic fashions prevailing among doc-
tors and coroners in particular places and times, a troublesome
adulterant of the evidence purporting to describe the already some-
times ambiguous matter of the exact bodily site of the primary
cancer. Thus part of the regional clustering seen on the maps, as
well as some of the hot spots, may reflect varying diagnostic
customs and fads along with the actual differences in cancer rates
between areas.
Data maps have a curious history. It was not until the seventeenth
century that the combination of cartographic and statistical skills
required to construct the data map came together, fully 5,ooo years
after the first geographic maps were drawn on clay tablets. And
many highly sophisticated geographic maps were produced cen-
turies before the first map containing any statistical material was
drawn.3 For example, a detailed map with a full grid was engraved
during the eleventh century A.D. in China. The Yu Chi Thu (Map
3Data maps are usually described as
of the Tracks of Yü the Great) shown here is described by Joseph
"thematic maps" in cartography. For a
thorough account, see Arthur H. Rob-
Needham as the
inson, Early Thematic Mapping in the
History of Cartography (Chicago, 1982).
 most remarkable cartographic work of its age in any
On the history of statistical graphics, see
culture, carved in stone in +1137 but probably dating from
H. Gray Funkhouser,“Historical Devel-
before +1100. The scale of the grid is 10o li to the.division.
opment of the Graphical Representation
The coastal outline is relatively firm and the precision of the
of Statistical Data," Osiris, 3 (November
network of river systems extraordinary. The size of the original,
1937), 269-404; and James R. Beniger
and Dorothy L.Robyn,“"Quantitative
which is now in the Pei Lin Museum at Sian, is about 3 feet
Graphics in Statistics: A Brief History,"
square. The name of the geographer is not known. .. . Anyone
American Statistician, 32 (February 1978),
who compares this map with the contemporary productions
1-11,
of European religious cosmography cannot but be amazed at
the extent to which Chinese geography was at that time ahead
4Joseph Needham, Science and Civilisa-
of the West. . . . There was nothing like it in Europe till the
tion in China (Cambridge, 19s9), vol. 3,
Escorial MS. map of about +15so. . . .4
546-547.


## стр. 18

GRAPHICALEXCELLENCE
21
黄山
川地每
百方
MT
CR
E. Chavannes,Les Deux Plus Anciens
Specimens dela Cartographie Chinoise,
Bulletin de PEcole Frangaise de P'Extreme
Orient, 3 (1903), 1-35, Carte B.


## стр. 19

22
GRAPHICAL PRACTICE
$ Ecce formulam,vfum,atque
ftructuram Tabularum Prolomri,cum quibufdam locis,in
quibus ftudiofus Geographie fefatis exercere poteft.
SEPTENTRIO.
pars fuperior.
3zi33134
I s.
31
31
C.CIDEN
Siniftra manus.
30
30
49
49
ienne
48
lonahn
47
46
33zl
33134
301
Z8
136137
pars inferior.
MERIDIES.
The 1546 edition of Cosmographia by Petrus Apianus contained
examples of map design that show how very close European car-
even approaching the bivariate scatterplot. But, according to the
historical record, no one had yet made the quantitative abstraction
of placing a measured quantity on the map's surface at the inter-
section of the two threads instead of the name of a city, let alone
the more difficult abstraction of replacing latitude and longitude
with some other dimensions, such as time and money. Indeed, it
was not until 1786 that the first economic time-series was plotted.


## стр. 20

GRAPHICALEXCELLENCE
23
AME
One of the first data maps was Edmond Halley's 1686 chart
5Norman J. W. Thrower, “Edmond
showing trade winds and monsoons on a world map.5 The detailed
Halley as a Thematic Geo-Cartogra-
pher," Annals of the Association of Amer-
section below shows the cartographic symbolization; with, as
ican Geographers, 59 (December 1969),
Halley wrote, “. . . the sharp end of each little stroak pointing out
6s2-676.
that part of the Horizon, from whence the wind continually comes;
and where there are Monsoons the rows of stroaks run alternately
backwards and forwards, by which means they are thicker [denser]
than elsewhere."
MaderaTh
BARBA
Variable Winds
Canary
es
Tambia
Calms
and
Tornado's
EdmondHalley,AnHistoricalAc-
count oftheTradeWinds,andMon-
soons,ObservableintheSeasBetween
andNeartheTropicks;WithanAt-
tempt to Assign the Phisical Cause of
Said Winds," Philosophical Transactions,
183 (1686), 153-168.


## стр. 21

24
GRAPHICALPRACTICE
An early and most worthy use of a map to chart patterns of
disease was the famous dot map of Dr. John Snow, who plotted
the location of deaths from cholera in central London for Sep-
tember 18s4. Deaths were marked by dots and, in addition, the
area's eleven water pumps were located by crosses. Examining the
scatter over the surface of the map, Snow observed that cholera
occurred almost entirely among those who lived near (and drank
from) the Broad Street water pump. He had the handle of the
6 E. W. Gilbert, "Pioneer Maps of Health
contaminated pump removed, ending the neighborhood epidemic
and Disease in England, Geographical
Journal, 124 (1958), 172-183. Shown here
which had taken more than soo lives.6 The pump is located at the
is a redrawing of John Snow's map. For
center of the map, just to the right of the D in BROAD STREET. Of
a reproduction and detailed analysis of the
original map, see Edward Tufte, Visual
course the link between the pump and the disease might have been
Explanations: Images and Quantities, Evidence
revealed by computation and analysis without graphics, with some
and Narrative (Cheshire, Connecticut,
good luck and hard work. But, here at least, graphical analysis
1997), Chapter 2. Ideally, see John Snow,
On the Mode of Communication of Cholera
testifies about the data far more efficiently than calculation.
(London, 185s).
Yards
50
100
50
150
dund x
Deoths from cholero
Charles Joseph Minard gave quantity as well as direction to the
data measures located on the world map in his portrayal of the
1864 exports of French wine:


## стр. 22

AUSTRALIE
Cableau yraplique.
Jiote pue le
ALLEMAGNE
RIQUE
FRANCE
MERIQUE
SUD
phiques et Cartes Figuratives de M. Minard,
1845-1869, a portfolio of his work held
by the Bibliotheque de I'Ecole Nationale
des Ponts et Chaussees, Paris.
AMERIQUE


## стр. 23

26
GRAPHICALPRACTICE
Computerized cartography and modern photographic techniques
have increased the density of information some 5,ooo-fold in the
best of current data maps compared to Halley's pioneering effort.
This map shows the distribution of 1.3 million galaxies (including
some overlaps) in the northern galactic hemisphere. The map
divides the sky into 1,024 X 2,222 rectangles. The number of gal-
axies counted in each of the 2,275,328 rectangles is represented by
ten gray tones; the darker the tone, the greater the number of
galaxies counted. The north galactic pole is at the center. The
sharp edge on the left results from the earth blocking the view
from the observatory. In the area near the perimeter of the map,
the view is obscured by the interstellar dust of the galaxy in which
we live (the Milky Way) as the line of sight passes through the
fattened disk of our galaxy. The curious texture of local clusters
of galaxies seen in this truly new view of the universe was not
anticipated by students of galaxies, who had, of course, micro-
scopically examined millions of photographs of galaxies before
seeing this macroscopic view. Although the clusters are clearly
evident (and accounted for by a theory of galactic origins), the
seemingly random filaments may be happenstance. The producers
of the map note the “strong temptation to conclude that the gal-
7 Michael Seldner, B. H. Siebers, Edward
J. Groth and P. James E. Peebles,"New
axies are arranged in a remarkable filamentary pattern on scales
Reduction of the Lick Catalog of
of approximately so to 1s°, but we caution that this visual impres-
Galaxies,"AstronomicalJournal,82(April
1977), 249-314. See Gillian R. Knapp,
sion may be misleading because the eye tends to pick out linear
"Mining the Heavens: The Sloan Digital
patterns even in random noise. Indeed, roughly similar patterns
Sky Survey," Sky & Telescope (August
are seen on maps constructed from simulated catalogs where no
1997),40-48; Margaret J.Geller and John
P. Huchra, “"Mapping the Universe,"
linear structure has been built in. . .
Sky & Telescope (August 1991), 134-139.
The most extensive data maps, such as the cancer atlas and the
count of the galaxies, place millions of bits of information on a
single page before our eyes. No other method for the display of
statistical information is so powerful.


## стр. 24

GRAPHICALEXCELLENCE
27


## стр. 25

28
GRAPHICAL PRACTICE
Time-Series
The time-series plot is the most frequently used form of graphic
8 A random sample of 4,ooo graphics
design.8 With one dimension marching along to the regular rhythm
drawnfrom1softheworld'snews-
papers and magazines published from
of seconds, minutes, hours, days, weeks, months, years, centuries, or
1974 to 198o found that more than 75
millennia, the natural ordering of the time scale gives this design a
percent of all the graphics published
were time-series.Chapter 3 reports more
strength and efficiency of interpretation found in no other graphic
on this.
arrangement.
This reputed tenth- (or possibly eleventh-) century illustration
of the inclinations of the planetary orbits as a function of time,
apparently part of a text for monastery schools, is the oldest known
example of an attempt to show changing values graphically. It
appears as a mysterious and isolated wonder in the history of data
graphics, since the next extant graphic of a plotted time-series
shows up some 8oo years later. According to Funkhouser, the
astronomical content is confused and there are difficulties in recon-
ciling the graph and its accompanying text with the actual move-
ments of the planets. Particularly disconcerting is the wavy path
9H.Gray Funkhouser,ANote on
ascribed to the sun.9 An erasure and correction of a curve occur
a Tenth Century Graph,Osiris, 1
near the middle of the graph.
(January1936),260-262.


## стр. 26

GRAPHICALEXCELLENCE
29
It was not until the late 17oos that time-series charts began to
appear in scientific writings. This drawing of Johann Heinrich
Lambert, one of a long series, shows the periodic variation in soil
temperature in relation to the depth under the surface. The greater
the depth, the greater the time-lag in temperature responsiveness.
Modern graphic designs showing time-series periodicities differ
little from those of Lambert, although the data bases are far larger.
J. H. Lambert, Pyrometrie (Berlin, 1779).
VOYAGER 2
NORTHERN SOURCE
SOUTHERN SOURCE
ELECTRIC FIELD (V ml)
10
56.2 kHz
3. kHz
17.8 kHz
10
20°
LATITUDE
MAGNETIC
JOVIGRAPHIC
-20°
R(R) 106.5
83.4
71.5
59.2
46.5
33.
19.3
JULY 2
JULY 3
JULY 4
JULY 5
JULY 6
JULY 7
JULY 8, i979
This plot of radio emissions from Jupiter is based on data collected
by Voyager 2 in its pass close by the planet in July 1979. The radio
intensity increases and decreases in a ten-hour cycle as Jupiter
rotates. Maximum intensity occurs when the Jovian north mag-
netic pole is tipped toward the spacecraft, indicating a northern
hemisphere source. A southern source was detected on July 7, as
the spacecraft neared the equatorial plane. The horizontal scale
shows the distance of the spacecraft from the planet measured in
terms of Jupiter radii (R). Note the use of dual labels on the hori-
zontal to indicate both the date and distance from Jupiter. The
entire bottom panel also serves to label the horizontal scale,
describing the changing orientation of the spacecraft relative to
Jupiter as the planet is approached. The multiple time-series
enforce not only comparisons within each series over time (as do
all time-series plots) but also comparisons between the three
D. A. Gurnett, W. S.Kurth, and F. L.
Scarf,Plasma Wave ObservationsNear
different sampled radio bands shown. This richly multivariate
Jupiter: Initial Results from Voyager
display is based on 453,6oo instrument samples of eight bits each.
2,"Science 206 (November 23, 1979),
The resulting 3.6 million bits were reduced by peak and average
987-991; and letter from Donald A.
Gurnett to Edward R. Tufte, June 27,
processing to the 18,9oo points actually plotted on the graphic.
1980.


## стр. 27

30
GRAPHICALPRACTICE
Time-series displays are at their best for big data sets with real
variability. Why waste the power of data graphics on simple lin-
ear changes,
which can usually be better summarized in one or two numbers?
Instead, graphics should be reserved for the richer, more complex,
more difficult statistical material. This New York City weather
summary for 198o depicts 1,888 numbers. The daily high and
low temperatures are shown in relation to the long-run average.
The path of the normal temperatures also provides a forecast of
expected change over the year; in the middle of February, for
instance, New York City residents can look forward to warming
at the rate of about 1.s degrees per week all the way to July,
the yearly peak. This distinguished graphic successfully organizes
a large collection of numbers, makes comparisons between different
parts of the data, and tells a story.
NEWYORKCITY'SWEATHERFOR1980
AUGUST
SEPTEMBER
HIGH
ANNUALTEMPERATURE
July21:102
100*
90*
LINEINDICATES
NORMALHIGH
1980
NORMAI
80*
70*
60*
60
.09
LINEINDICATES
NORMALLOW
LOW
DEC.25:-19
10°
PRECIPITATIONININCHES
Total Precipitation tor 198...
Normal Precipitation..
.40.19
ACTUALNC
ACTUALN
ACTUALNORMAL
ACTUAL
ACTUALNC
CTUAL
ACTUAL
75
50
25
New York Times, January 11, 1981, P. 32.


## стр. 28

GRAPHICALEXCELLENCE
31
PARIS
Moret
MONTEREAU
Laroche
TONNERRE
Lorlawne
DIJON
Chagry
Chalonv
MACON
Cer
LYONPe
1Q1W
MINUIT
(312 GI.)
10
E.J. Marey, La methode graphique (Paris,
188s), p. 20. The method is attributed
to the French engineer, Ibry.
10
MID1
A design with similar strengths is Marey's graphical train sched-
ule for Paris to Lyon in the 188os. Arrivals and departures from a
station are located along the horizontal; length of stop at a station
is indicated by the length of the horizontal line. The stations are
separated in proportion to their actual distance apart. The slope
of the line reflects the speed of the train: the more nearly vertical
the line, the faster the train. The intersection of two lines locates
the time and place that trains going in opposite directions pass
each other.
In 1981 a new express train from Paris to Lyon cut the trip to
under three hours, compared to more than nine hours when Marey
published the graphical train schedule. The path of the modern
TGv (train a grande vitesse) is shown, overlaid on the schedule of
10o years before:
10
101W


## стр. 29

32
GRAPHICALPRACTICE
The two great inventors of modern graphical designs were J. H.
10Laura Tilling, “"Early Experimental
Lambert (1728-1777), a Swiss-German scientist and mathematician,
Graphs, British Journal for the History
of Science, 8 (197s), 193-213.
The first known time-series using economic data was published in
Playfair's remarkable book, The Commercial and Political Atlas (Lon-
don, 1786). Note the graphical arithmetic, which shows the shift-
ing balance of trade by the difference between the import and
export time-series. Playfair contrasted his new graphical method
with the tabular presentation of data:
Information, that is imperfectly acquired, is generally as imper-
fectly retained; and a man who has carefully investigated a
printed table, finds, when done, that he has only a very faint
and partial idea of what he has read; and that like a figure
imprinted on sand, is soon totally erased and defaced. The
amount of mercantile transactions in money, and of profit or
loss, are capable of being as easily represented in drawing, as
any part of space, or as the face of a country; though, till now,
it has not been attempted. Upon that principle these Charts
were made; and, while they give a simple and distinct idea,
they are as near perfect accuracy as is any way useful. On
inspecting any one of these Charts attentively, a sufficiently
distinct impression will be made, to remain unimpaired for a
considerable time, and the idea which does remain will be
simple and complete, at once including the duration and the
amount. [pages 3-4]
For Playfair, graphics were preferable to tables because graphics
showed the shape of the data in a comparative perspective. Time-
CHART of all the IMPORTS and EXPORTS  and hon ENGLAND
FromtheYear10oto 1782 byWPlayfar
BAVOUR
BALLA
The Diirion at the Bottom,earhreli YEARS & thare on the Righthand MIILIoNS gPoUNDs
Publchilar theilatdid Za"duyrg8s


## стр. 30

GRAPHICAL EXCELLENCE 33
series plots did this, and all but one of the 44 charts in the first
edition of The Commercial and Political Atlas were time-series. That
one exception is the first known bar chart, which Playfair invented
because year-to-year data were missing and he needed a design to
portray the one-year data that were available. Nonetheless he was
skeptical about his innovation:
This Chart is different from the others in principle, as it does
not comprehend any portion of time, and it is much inferior
in utility to those that do; for though it gives the extent of the
different branches of trade, it does not compare the same
branch of commerce with itself at different periods; nor does
it imprint upon the mind that distinct idea, in doing which,
the chief advantage of Charts consists: for as it wants the di-
mension that is formed by duration, there is no shape given
to the quantities. [page 101]
He was right: small, noncomparative, highly labeled data sets
usually belong in tables.
JerneyKe,
hedand
Bland
Cmnland
Braigal
Helland
Jhroden
We Indee
Beland.
The chart does show, at any rate, the imports (cross-hatched
lines) and exports (solid lines) to and from Scotland in 1781 for
17 countries, which are ordered by volume of trade. The horizontal
scale is at the top, possibly to make it more convenient to see in
plotting the points by hand. Zero values are nicely indicated both
by the absence of a bar and by a “o."' The horizontal scale mis-
labels for the vertical scale on the right side of the page (suggest-
ing that he plotted the data points using his left hand).


## стр. 31

34
GRAPHICALPRACTICE
Playfair's last book addressed the question whether the price of
wheat had increased relative to wages. In his Letter on our agricul-
tural distresses, their causes and remedies; accompanied with tables and
copper-plate charts shewing and comparing the prices of wheat, bread and
labour, from 1565 to 1821, Playfair wrote:
You have before you, my Lords and Gentlemen, a chart of
the prices of wheat for 2so years, made from official returns;
on the same plate I have traced a line representing, as nearly as
I can, the wages of good mechanics, such as smiths, masons,
and carpenters, in order to compare the proportion between
them and the price of wheat at every different period. . . . the
main fact deserving of consideration is, that never at any former
period was wheat so cheap, in proportion to mechanical labour,
as it is at the present time. . . . [pages 29-31]
Here Playfair plotted three parallel time-series: prices, wages, and
the reigns of British kings and queens.
1tCentny
174Centurry
18"Century
19Century
OCHARTO
Shewingat OneHew
Bie TheOuurlerofWhent,
&Wigea or Labour by the Week
ThYmz1563 to182
WILLIAM PLAYEATR
1788
5ir enchhinstont
The history and genealogy of royalty was long a graphical favorite.
sets of facts about English rulers into a time-series that conveys a
sense of the march of history. Marey (1830-1904) also pioneered
the development of graphical methods in human and animal
physiology, including studies of horses moving at different paces,


## стр. 32

GRAPHICALEXCELLENCE
35
06
1800
1850
1700
1750
0+
1860
Georges 1ej
Gedrges i
Regence
Georges !
Georges IV
Guillaume
Victoria
Durees reldtives
 des periddes de paix et
de
Guerre
E.J. Marey, La Methode Graphique (Paris,
188s), p. 6.
..........
.......
..........
...........
......
E.J.Marey,Movement (London,189s)
Beginning with the tracks of the horse,
the time-series are from pages 191, 224,
222,26s,60,and 61.
Ordinary
Amle.
Walk
Quick
Jog-trot.
Gaullop.
walk.
(long stride).
walk.


## стр. 33

36
GRAPHICALPRACTICE
the movement of a starfish turning itself over (read images from
the bottom upwards),
the undulations of the dorsal fin of a descending sea-horse,
as well as the advance of the gecko.
Marey's man in black velvet, photographed in stick-figure images,
became the time-series forerunner of Marcel Duchamp's Nude
Descending a Staircase.


## стр. 34

GRAPHICAL EXCELLENCE 37
The problem with time-series is that the simple passage of time
is not a good explanatory variable: descriptive chronology is not
causal explanation. There are occasional exceptions, especially when
there is a clear mechanism that drives the Y-variable. This time-
series does testify about causality: the outgoing mail of the U.S.
House of Representatives peaks every two years, just before the
election day:
6o - Monthly outgoing
mail workioad,
millions of units
October 1970
October 1972
October 1968
40 -
20 -
1967
1968
1969
1970
1971
1972
The graphic is worth at least 7oo words, the number used in a
free mailing privileges to advance their re-election campaigns:
FRANKED MAIL TIE
for sending them as an integral founding of therepubic,and franked newsletter to his old Doleof Kansas,Peter H.Domi-i.SenatorTower'suseot
part ofamodel re-election cam-oniy Congress polices against|constituents after he had lelgnick of Colorado,Charles McC franked mail in his 1972 cam.
TO YOTING SHOWN
JSenatorJohnG.Tower,Re
Complaints of political use
paign wasdocumented bymem-
jtoregainhis oldpost.
publican of Texas, mailedmore of the free-mailing privilege,
Practice Documented
ist,Leew.MacGregor,wrote
Tom Loeffler, a high-ranking
Seldomhas the,
political
letters at taxpayer expense as are heard every election year.
proposal for.the,useofcampaignaide,wrotein amem
ifrankedmailby.his chief, Sena-orandum
datedOct.27.
Testimony Finds theVolume
tor Javits, in 1973.
well documented as in recent
effort and received campalign and cost of franked mail has
1972,thatduringthecampaigm
Rises Before Elections
testimony and documents filed
ina Federal CourtbyCommon
wiu limit what out-of-office
in response.
franked mail program can.be special interest letterstotaling
Cause,the lobby group,which.
gSenator JacobK.Javits,Re-challengers can spend tounseat
togettherecipientofthemailapproximately803,333franked
is suing for an end to tax-fi.
WASHINGTON,June1(AP) publican of New York,.gave incumbents.
a/nanced mass maillingsby Con-
written approval in 1973 for
In1972..Congresspasseda
-Newcourttestimonyanddoc-
particular stand youhave taken,Mr.Towerwas not available
or a bill you have introduced;for comment. His administra-
For example, Joyce P.Baker.
Ithe kind of identification thattive assistant,Elwin Skiles.
Ican be translated into a voteisaidthe
pay off atthepolls.He focused an election,The sponsor.
taxpayer expenseis-tied direct-
Senator'suse of
Jfrankedmail in 1972waswith-
Mr.MacGregor said.
Morris K. Udall, Democrat of she wanted to set up direct-
ot Senate and House members.needed votes.
Jin the law.and hedefended
Accordingto materialfiled
gThevolume of "officialArizona,said in an interview mail programs for Republican
in  lawsult in Federal Court:Congressicnal mali rises
country and couldnot bePostal Service figures show
reached.
His administrativethat in the 12 months before
assistant,
gram is tohelp an incumbent
of the frank.
direct-mail experts on the pub-before thegeneral election.
Donald Kellerman,November..1973,Congress sent
she
Mr.Udall urged a_60-day Senator get re-elected,
lic payroll to advisethem on
None of this activity neces-
mail.
don, since Congress has wide mailings and said he favoredShe,was put on the Senate
privileges toget votes.
"It is a standard device toimonths, covering,the election
qAn election manual pre-
paredfor,SenateDemocratsmail.Congressgave.itseif.thealloweddefeatedRepresenta-
refers tonewsletters as a"ftree righi to send oficialmail at iveFrank MClark,Democrat ihatduring thattimeshe aided is doingherein Washington,percentabout what's happen
aRepublican Senators Robert J.ibe said.
theof Pennsylvania,
send
forum,and sets up a timetableiGovernment expense
to
at
ing." Mr. Skiles said.


## стр. 35

38
GRAPHICALPRACTICE
Time-series plots can be moved toward causal explanation by
11 See William S. Cleveland and Irma J.
smuggling additional variables into the graphic design. For example,
Terpenning,"GraphicaiMethodsfor
Seasonal Adjustment,Journal of the
this decomposition of economic data, arraying 1,296 numbers,
American Statistical Association77 (March
breaks out the top series into seasonal and trading-day fuctuations
1982)，52-62.
(which dominate short-term changes) to reveal the long-run trend
adjusted for inflation. (Note a significant defect in the design,
however: the vertical grid conceals the height of the December
Julius Shiskin,“Measuring Current Eco-
peaks.) The next step would be to bring in additional variables to
nomic Fluctuations,'Statistical Reporter
explain the transformed and improved series at the bottom.11
(July 1973), p. 3.
Systematic and Irregulor Components of Total Retoil Sales, United States
Billions
doilars
44
40
36
32
28
sted dato
24
↓20
Percent
Holiday variation
7105
100
Percen't
Trading day variation
$6.
105 
100 
95
Seasonal variotion
Percent
120
110
100
Percent
90
105-
lrregular component
Billions
100
of
95--
dollars
736
132
736
J36
J32
Trend-cycle component
Billions
of
dollars
32
MCD curve
28
Seasonally adjusted
series
24
Deflated Retail Sales
20
1861
1950
1962
5361
99G1
1967
1963
1970
6961


## стр. 36

GRAPHICALEXCELLENCE
39
Finally, a vivid design (with appropriate data) is the before-after
time-series:
Time of day (PST)
12
15
18
21
24
(00)
LN2 transfer
February14,1982
A monopole?
Cabrera's candidate monopole signal looms over a disturbance caused by a liquid nitrogen
M. Mitchell Waldrop, "In Search
transfer earlier in the day.The jump in magnetic fux through the superconducting detector
loop (orequivalently,the jump in the loop's supercurrent)is just the rightmagnitude to be a
of the Magnetic Monopole," Science
monopole.Moreover,the current remained stablefor manyhoursafterward.
(June 4, 1982), p. 1087.
And before and after the collapse of a bridge on the Rhone in 184o:
Pont de Bourg-S! Andeol sur le Rhone.
2.Youbre
Charles Joseph Minard, “"De la Chute
des Ponts dans les grandes Crues,
(October 24,186), Figure 3, in Minard,
Collection de ses brochures (Paris, 1821-
1869), held by the Bibliotheque de
I'Ecole Nationale des Ponts et Chaussees,
Paris.


## стр. 37

40
GRAPHICAL PRACTICE
Narrative Graphics of Space and Time
An especially effective device for enhancing the explanatory power
of time-series displays is to add spatial dimensions to the design of
the graphic, so that the data are moving over space (in two or three
dimensions) as well as over time. Three excellent space-time-story
graphics illustrate here how multivariate complexity can be subtly
integrated into graphical architecture, integrated so gently and
unobtrusively that viewers are hardly aware that they are looking
into a world of four or five dimensions. Occasionally graphics are
belligerently multivariate, advertising the technique rather than
the data. But not these three.
The first is the classic of Charles Joseph Minard (1781-1870), the
French engineer, which shows the terrible fate of Napoleon's army
in Russia. Described by E. J. Marey as seeming to defy the pen of
the historian by its brutal eloquence,12 this combination of data map
12 E. J. Marey, La methode graphique
and time-series, drawn in 1869, portrays a sequence of devastating losses
(Paris, 188s), p. 73. For more on Minard,
see Arthur H. Robinson, “The Thematic
suffered in Napoleon's Russian campaign of 1812. Beginning at left
Maps of Charles Joseph Minard," Imago
on the Polish-Russian border near the Niemen River, the thick tan
Mundi, 21 (1967), 95-108.
fow-line shows the size of the Grand Army (422,ooo) as it invaded
Russia in June 1812. The width of this band indicates the size of the
army at each place on the map. In September, the army reached
Moscow, which was by then sacked and deserted, with 1oo,oo0
men. The path of Napoleon's retreat from Moscow is depicted by
the darker, lower band, which is linked to a temperature scale and
dates at the bottom of the chart. It was a bitterly cold winter, and
many froze on the march out of Russia. As the graphic shows, the
crossing of the Berezina River was a disaster, and the army finally
struggled back into Poland with only 1o,ooo men remaining. Also
shown are the movements of auxiliary troops, as they sought to
protect the rear and the flank of the advancing army. Minard's
graphic tells a rich, coherent story with its multivariate data, far
more enlightening than just a single number bouncing along over
time. Six variables are plotted: the size of the army, its location
on a two-dimensional surface, direction of the army's movement,
and temperature on various dates during the retreat from Moscow.
Upper image from Charles Joseph Minard
At upper right we see Minard's French original, which was printed
Tableaux Graphiques et Cartes Figuratives de
M. Minard, 1845-1869, Bibliotheque de
as a two-color lithograph in the form of a small poster. And at
I'Ecole Nationale des Ponts et Chaussees,
lower right, our English translation.
Paris, item 28 (62 by 25 cm, or 25 by 10 in).
English translation by Dawn Finley and
redrawing by Elaine Morse, completed
It may well be the best statistical graphic ever drawn.
August 2002.


## стр. 38

Carte iguralive deo peetis,suceosises en
Russie 1812 ~/813.
Fes mowls i'houmes prisents domufrepriseulis pardesdang
gurs &es gones celocies i aidon-'mmillimeriepowt-siacuiflebonsmes; ils Jomde plus ceeits on liawers
MOSCOU
esRenseiguementeqni om-beroi Sresocrlacaak.omlutpuisic
aus las ouetags ie nont, Chier, deigur, deFezendac, de Chumbray elijonmal iuisiuse Jacoly phauinse l'crmie Sepuis Re 28 Ootole
hililow
mss CchavetWhlok,aaicularjonto macbi avl'aemit!
Polotrk
Cloubakoe
Xowne
Wilnd
Smogyoni
1.000
Mslodeune
Stera
Jokiom
TABLEAU CRAPHIOUE dela temperatuge en degiris dy thermomctre de Reaumr au dessous de zcao.
Ziro le 1881
Pluie 24 81
La Cavagrets paientsu gelep
-21e149m
26:107x
-30*106x
30 dgrt
duny-r Regai, I Pa.SY Marie S! Cei Pori.
Higurative Map of the oucesive
osoeo in mew of tBe enucb xny in, thc Rusiaw Caupaign 1812 ~1813.
Drawup ly Il. inxzo, Duepelor Gencral of Biogs aue onas ia relivemeut.
Lario,ovembe20,186g
Bewules of uenpresut auefepredcutes By tbe wistho of tbe coloud gos ulaalof onemilimde fotwey lu thooan meu, thy afuctberwiten acoss
Tbe ifomationu
EMOSCOW
tbe fones. Butes besiguates tbe men wbo rutacno Nwsia tbe Black tbe
oxwbolaei
wbic bas.dewed lo OrawuptlemapBasBeu artiacea
fronitbe werks of nontChicr, ofigur, of ezenoacy of Chambray ane tbeupuliseo siay fJacob,tleplumacisrftbeClmy sue Oeole28g.
oBe jgwibyebimaio,hasum tbattopiumllaaaouwboba leelaai
an Mogilev ma Banaijgined arouna Ocha and Mitilok, Ba always macbes wilh le arny.
Polotsk
Moinist
Clubokos
Doraboy
Viad
Smcdenat
Smorgani
20,000
00021
Covam bguway From (Kpaf Shao)
Bobr
CRAPHIC TABLE of the temperalure in degrees of the Reaumur Chernometer below zero.
Oeleker 18
The Cawecks pasu the prozent
Winov at u galop.
9.Hovember9
-#5 -15
20:Novemker 28
21. November 14
26:Deember7
30°DecemberG
ir,t,Pe.S!YouSyoiPuin.


## стр. 39

42
GRAPHICALPRACTICE
The next time-space graphic, drawn by a computer, displays
Los Angeles Times, July 22, 1979; based
the levels of three air pollutants located over a two-dimensional
on work of Gregory J.McRae, Cali-
fornia Institute of Technology.
surface (six counties in southern California) at four times during
the day. Nitrogen oxides (top row) are emitted by power plants,
refineries, and vehicles. Refineries along the coast and Kaiser Steel's
Fontana plant produce the post-midnight peaks shown in the first
panel; traffic and power plants (with their heavy daytime demand)
send levels up during the day. Carbon monoxide (second row) is
low after midnight except out at the steel plant; morning traffic
then begins to generate each day's ocean of carbon monoxide,
with the greatest concentration at the convergence of five freeways
in downtown Los Angeles. Reactive hydrocarbons (third row),
like nitrogen oxides, come from refineries after midnight and then
increase with traffic during the day. Each of the 12 time-space-
pollutant slices summarizes pollutants for 2,4oo spatial locations
(2,400 squares five kilometers on a side). Thus 28,800 pollutant
readings are shown, except for those masked by peaks.
The air pollution display is a small multiple. The same graphical
design structure is repeated for each of the twelve slices or multi-
ples. Small multiples are economical: once viewers understand the
design of one slice, they have immediate access to the data in all
the other slices. Thus, as the eye moves from one slice to the next,
the constancy of the design allows the viewer to focus on changes
in the data rather than on changes in graphical design.
VENTURA
BOUNDARYOFS.C.A.
OSANGELES
SANTA BARBARA↑
ANBERNARDINO
COUNTY
COUNTY
RIVERSIDE
COUNTY
Midnlght
Noon
3 p.m.
to 9 a.m.
to 3 a.m.
to 3 p.m.
NITROGEN OXIDES
to 6 p.m.
CARBONMONOXIDE
REACTIVE
HYDROCARBONS


## стр. 40

GRAPHICALEXCELLENCE
43
Our third example of a space-time-story graphic ingeniously
L. Hugh Newman, Man and Insects
mixes space and time on the horizontal axis. This design moves
(London, 196s), pp. 104-105.
well beyond the conventional time-series because of its clever
plotting field, with location relative to the ground surface on the
vertical axis and time/space on the horizontal. The life cycle of
the Japanese beetle is shown.
May
June
1February
March
April
July
January
August ISeptember] October  November ; December
More Abstract Designs: Relational Graphics
The invention of data graphics required replacing the latitude-
longitude coordinates of the map with more abstract measures not
based on geographical analogy. Moving from maps to statistical
graphics was a big step, and thousands of years passed before this
step was taken by Lambert, Playfair, and others in the eighteenth
century. Even so, analogies to the physical world served as the
conceptual basis for early time-series. Playfair repeatedly compared
his charts to maps and, in the preface to the first edition of The
Commercial and Political Atlas, argued that his charts corresponded
to a physical realization of the data:
Suppose the money we pay in any one year for the expence
of the Navy were in guineas, and'that these guineas were laid
down upon a large table in a straight line, and touching each
other, and those paid next year were laid down in another


## стр. 41

44
GRAPHICALPRACTICE
straight line, and the same continued for a number of years:
*D*
these lines would be of different lengths, as there were fewer
or more guineas; and they would make a shape, the dimensions
THE
of which would agree exactly with the amount of the sums;
STATISTICAL BREVIARY;
and the value of a guinea would be represented by the part of
space which it covered. The Charts are exactly this upon a
ON APRINCIPLEENTIRELY NEW,
small scale, and one division represents the breadth or value of
THE RESOURCES
ten thousand or an hundred thousand guineas as marked, with
OY EVERY
STATEANDKINGDOMINEUROPE;
the same exactness that a square inch upon a map may represent
a square mile of country. And they, therefore, are a represen-
ILLUSTRATED WITU
STAINED COPPER-PLATSCHARTS,
tation of the real money laid down in different lines, as it was
RPRESENTISG TRY
originally paid away. [pages ili-iv]
PHYSICAL POWERS OF EACH DISTINCT NATION
WITHEASEANDPERSPICUITY,
By WILLIAM PLAYFAIR.
Fifteen years later in The Statistical Breviary, his most theoretical
book about graphics, Playfair broke free of analogies to the phys-
A SIMILAREXHIRITION OFTHERULINGPOWERS
OF HINDOOSTAN.
ical world and drew graphics as designs-in-themselves.
One of four plates in The Statistical Breviary, this graphic is dis-
LONDON:
PiedyBewisyBolkCoun,FlatSu
tinguished by its multivariate data, the use of area to depict quan-
tity, and the pie chart--in apparently the first application of these
1801.
devices. The circle represents the area of each country; the line on
the left, the population in millions read on the vertical scales; the
line on the right, the revenue (taxes) collected in millions of pounds
sterling read also on the vertical scale; and the “dotted lines drawn
between the population and revenue, are merely intended to con-
nect together the lines belonging to the same country. The ascent
fat
geErtent thePophataon gRevenues
thePRNCIPALNATIONSofEUROPEatheo
European
Domisions
Asiaie Dorninionr
Kussian Pm
Puhgphelar shk dr direts.


## стр. 42

GRAPHICAL EXCELLENCE 45
of those lines being from right to left, or from left to right, shews
whether in proportion to its population the country is burdened
with heavy taxes or otherwise" (pages 13 -14). The slope of the
dotted line is uninformative, since it is dependent on the diameter
of the circle as well as the height of the two verticals. However,
the sign of the slope does make sense, taking Playfair to his familiar
point about what he regarded as excessive taxation in Britain
(sixth circle from the right, with the slope running opposite to
most countries). Playfair was enthusiastic about the multivariate
arrangement because it fostered comparisons:
The author of this work applied the use of lines to matters of
commerce and finance about fifteen years ago, with great
success. His mode was generally approved of as not only facili-
tating, but rendering those studies more clear, and retained
more easily by the memory. The present charts are in like
manner intended to aid statistical studies, by shewing to the
eye the sizes of different countries represented by similar forms,
for where forms are not similar, the eye cannot compare them
easily nor accurately. From this circumstance it happens, that
we have a more accurate idea of the sizes of the planets, which
are spheres, than of the nations of Europe which we see on
the maps, all of which are irregular forms in themselves as well
as unlike to each other. Size, Population, and Revenue, are the
three principal objects of attention upon the general scale of
statistical studies, whether we are actuated by curiosity or
interest; I have therefore represented these three objects in one
view. . . . [page 1s]
But here Playfair had a forerunner-and one who thought more
clearly about the abstract problems of graphical design than did
Playfair, who lacked mathematical skills. A most remarkable and
explicit early theoretical statement advancing the general (non-
analogical) relational graphic was made by J. H. Lambert in 176s,
35 years before The Statistical Breviary:
We have in general two variable quantities, x, y, which will
be collated with one another by observation, so that we can
determine for each value of x, which may be considered as an
abscissa, the corresponding ordinate y. Were the experiments
or observations completely accurate, these ordinates would
give a number of points through which a straight or curved
line should be drawn. But as this is not so, the line deviates to
a greater or lesser extent from the observational points. It must
13Johann Heinrich Lambert, Beytrage
therefore be drawn in such a way that it comes as near as
zum Gebrauche der Mathematik und deren
possible to its true position and goes, as it were, through the
Anwendung (Berlin, 176s), as quoted in
middle of the given points.13
Laura Tilling, “Early Experimental
Graphs," British Journal for.the History
of Science, 8 (1975), 204-205.


## стр. 43

46
GRAPHICALPRACTICE
Lambert drew a graphical derivation of the evaporation rate of
J. H. Lambert, ""Essai d'hygrometrie ou
water as a function of temperature, according to Tilling. The
sur la mesure de I'humidite," Memoires
de I'Academie Royale des Sciences et Belles-
analysis begins with two time-series: DEF, showing the decreasing
Lettres .. . 1769 (Berlin, 1771), plate 1,
height of water in a capillary tube as a function of time, and ABC,
facing p. 126; from Tilling's article.
the temperature. The slope of the curve DEr is then taken (note the
tangent DEG) at a number of places, yielding the rate of evaporation:
26
23
20
To complete the graphical calculus, the measured rate is plotted
20
30
10
bo
Thus, by the early 18oos, graphical design was at last no longer
dependent on direct analogy to the physical world-thanks to the
work of Lambert and Playfair. This meant, quite simply but quite
profoundly, that any variable quantity could be placed in rela-
tionship to any other variable quantity, measured for the same
units of observation. Data graphics, because they were relational
and not tied to geographic or time coordinates, became relevant


## стр. 44

GRAPHICALEXCELLENCE
47
to all quantitative inquiry. Indeed, in modern scientific literature,
about 4o percent of published graphics have a relational form,
with two or more variables (none of which are latitude, longitude,
or time). This is no accident, since the relational graphic--in its
barest form, the scatterplot and its variants-is the greatest of all
graphical designs. It links at least two variables, encouraging and
even imploring the viewer to assess the possible causal relationship
between the plotted variables. It confronts causal theories that X
causes Y with empirical evidence as to the actual relationship be-
tween X and Y, as in the case of the relationship between lung
cancer and smoking:
CRUDE MALE DEATH RATE FOR LUNG CANCER
IN195OANDPERCAPITACONSUMPTIONOF
500
GREAT BRITAIN
400
FINLAND
DEATHS PER MILLION
300
SWITZERLAND
r = 0.73 ± 0.30
HOLLAND
200
U.S.A.
DENMARK *
AUSTRALIA
CANADA
*SWEDEN
100
NORWAY
ICELAND
ReportoftheAdvisoryCommitteeto
theSurgeonGeneral, SmokingandHealth
(Washington, D.C., 1964), P. 176; based
on R. Doll, “"Etiology of Lung Cancer,"
250
500
750
1000
1250
1500
Advances in Cancer Research, 3 (195s),
CIGARETTE CONSUMPTION
1-50.


## стр. 45

48
GRAPHICALPRACTICE
These small-multiple relational graphs show unemployment and
Paul McCracken, et al., Towards Full
inflation over time in “Phillips curve"' plots for nine countries,
Employment and Price Stability (Paris,
1977), p. 106.
demonstrating the collapse of what was once thought to be an
inverse relationship between the variables.
Inflationand Unemployment Rates
Per cent
Canada
United States
Japan
CPI
74
74
-5 10
Increase
10
20
76
15
73
69
76
69
72
10
63
66
70
71
58
58
72
67
67
60
60
64
59
64
56
56
61
627
56
1.0
1.4
1.8
2.2
Male unemployment rate
UnitedKingdom
France
Germany
74
73
25
75
12
75
20
76
10
15
76
66
71
10
73
72
65
72
70
69
67
1.4
1.8
2.2
2.6
Sweden
Netherlands
Italy
75
76
10
74
10
74
76
16
76
70
69
12
72
63
65<
62
67
72
62
064
69
68
59
70
167
1.0
1.5
2.0
2.5


## стр. 46

GRAPHICALEXCELLENCE
49
Theory and measured observations diverge in the physical sci-
ences, also. Here the relationship between temperature and the
thermal conductivity of copper is assessed in a series of measure-
ments from different laboratories. The connected points are from
a single publication, cited by an identification number. The very
different answers reported in the published literature result mainly
from impurities in the samples of copper. Note how effectively
the graphic organizes a vast amount of data, recording findings
of hundreds of studies on a single page and, at the same time,
enforcing comparisons of the varying results.
RECOMMENDED
THERMAL CONDUCTIVITY OF
COPPER
THERMAL CONDUCTIVITY, W cm"
RECOMMENDED
(liquid)
TEMPERATURE,K
C. Y. Ho, R. W. Powell, and P. E. Liley,
Thermal Conductivity of the Elements: A
Comprehensive Review, supplement no.
1, Journal of Physical and Chemical
Reference Data, 3 (1974), I-244.


## стр. 47

50
GRAPHICALPRACTICE
Finally, two relational designs of a different sort--wherein the
E. C. Zeeman, "Catastrophe Theory,"
data points are themselves data. Here the effect of two variables
Scientific American, 234 (April 1976), 67;
based on Konrad Z. Lorenz, King
interacting is portrayed by the faces on the plotting field:
Solomon's Ring (New York, 1952).
FEAR
RAGE
And similarly, the varying sizes of white pine seedlings after
growing for one season in sand containing different amounts of
calcium, in parts per million in nutrient-sand cultures:
300
600
50
100
900
H. L. Mitchell, The Growth and Nutrition
of White Pine Seedlings in Cultures with
Varying Nitrogen, Phosphorus, Potassium
and Calcium, The Black Rock Forest
Bulletin No. 9 (Cornwall-on-the
Hudson, New York, 1939), P. 70.


## стр. 48

GRAPHICAL EXCELLENCE S1
Principles of Graphical Excellence
Graphical excellence is the well-designed presentation of interesting
data-a matter of substance, of statistics, and of design.
Graphical excellence consists of complex ideas communicated
with clarity, precision, and efficiency.
Graphical excellence is that which gives to the viewer the greatest
number of ideas in the shortest time with the least ink in the
smallest space.
space
ink
ideas
time
Graphical excellence is nearly always multivariate.
And graphical excellence requires telling the truth about the data.


## стр. 49

As to the propriety and justness of representing sums of money, and time,
by parts of space, tho' very readily agreed to by most men, yet a few seem
to apprehend that there may possibly be some deception in it, of which
they are not aware. . :
William Playfair, The Commercial and Political Atlas (London, 1786)
People said: “" With the chart on the wall, with the figures published, let's
emulate and rouse our enthusiasm in production."
State Statistical Bureau of the People's Republic of China,
Statistical Work in the New China (Beijing, 1979)
Get it right or let it alone.
The conclusion you jump to may be your own.
James Thurber, Further Fables for Our Time (New York, 1956)


## стр. 50

Graphical Integrity
For many people the first word that comes to mind when they think
about statistical charts is “lie." No doubt some graphics do distort
the underlying data, making it hard for the viewer to learn the
truth. But data graphics are no different from words in this regard,
for any means of communication can be used to deceive. There
is no reason to believe that graphics are especially vulnerable to
exploitation by liars; in fact, most of us have pretty good graphical
lie detectors that help us see right through frauds.
Much of twentieth-century thinking about statistical graphics has
been preoccupied with the question of how some amateurish chart
might fool a naive viewer. Other important issues, such as the
use of graphics for serious data analysis, were largely ignored.
At the core of the preoccupation with deceptive graphics was the
assumption that data graphics were mainly devices for showing
the obvious to the ignorant. It is hard to imagine any doctrine
more likely to stifle intellectual progress in a field. The assump-
tion led down two fruitless paths in the graphically barren years
municatively dynamic," overdecorated and exaggerated (other-
wise all the dullards in the audience would fall asleep in the face
of those boring statistics). Second, that the main task of graphical
analysis was to detect and denounce deception (the dullards could
not protect themselves).
Then, in the late 196os, John Tukey made statistical graphics
respectable, putting an end to the view that graphics were only
for decorating a few numbers. For here was a world-class data
analyst spinning off half a dozen new designs and, more impor-
tantly, using them effectively to explore complex data.1 Not a
word about deception; no tortured attempts to construct more
graphical standards" in a hopeless effort to end all distortions.
Instead, graphics were used as instruments for reasoning about
1John W.Tukey and Martin B.Wilk,
"Data Analysis and Statistics: Techniques
quantitative information. With this good example, graphical work
and Approaches," in Edward R. Tufte,
has come to fourish.
ed., The Quantitative Analysis of Social
Problems (Reading, Mass., 1970), 370-
Of course false graphics are still with us. Deception must always
390; and John W. Tukey,"Some
be confronted and demolished, even if lie detection is no longer
Graphic and Semigraphic Displays,"in
at the forefront of research. Graphical excellence begins with telling
T. A. Bancroft, ed., Statistical Papers in
Honor of George W. Snedecor (Ames,
the truth about the data.
Iowa, 1972), 293-316.


## стр. 51

GRAPHICALPRACTICE
Here are several graphics that fail to tell the truth. First, the case
of the disappearing baseline in the annual report of a company that
would just as soon forget about 1970. A careful look at the middle
panel reveals a negative income in 1970, which is disguised by
having the bars begin at the bottom at approximately minus
$4,200,000:
Day Mines, Inc., 1974 Annual Report, p. 1.
NET INCOME
OPERATING
EXPLORATION &
REVENUES
(LOSS)
DEVELOPMENT
EXPENDITURES
$7382.59
$1.647.001
$1,435,102
$1,226.007
$6,814,503
1561255
54.916.444
$4,520,362
5397.747
5351,341
$3,549,385
585.149
$75.243
1972
1970
1971
1974
1973
1970
9711972
1971
1973
1970
1974
1972
This pseudo-decline was created by comparing six months'
worth of payments in 1978 to a full year's worth in 1976 and 1977,
with the lie repeated four times over.
Commission Payments
$109
To Travel Agents
5102
$100
In milions of dollars
584
570
$50
TWA
EASTERN
UNITED
AIRLINES
New York Times, August 8, 1978, p.D-1.


## стр. 52

GRAPHICALINTEGRITY
And sometimes the fact that numbers have a magnitude as well
as an order is simply forgotten:
Comparative Annual Cost per Capita for care of Insane in
$213
$214
PittsburghCityHomesandPennsylvaniaStateHospitals.
$147
$172
$198
258886
Pittsburgh
Warren
Pittsburgh Civic Commission, Report on
Expenditures of the Department of Charities
(Pittsburgh, 1911), p. 7.
What is Distortion in a Data Graphic?
A graphic does not distort if the visual representation of the data
is consistent with the numerical representation. What then is the
“"visual representation" of the data? As physically measured on the
surface of the graphic? Or the perceived visual effect? How do we
know that the visual image represents the underlying numbers?
One way to try to answer these questions is to conduct experi-
ments on the visual perception of graphics-having people look
at lines of varying length, circles of different areas, and then
recording their assessments of the numerical quantities.
I think I see that area B
is 3.14 times bigger than
area A. Is that correct?
Such experiments have discovered very approximate power laws
relating the numerical measure to the reported perceived measure.
For example, the perceived area of a circle probably grows some-
what more slowly than the actual (physical, measured) area:
the reported perceived area = (actual area), where x = .8±.3,
a discouraging result. Different people see the same areas somewhat


## стр. 53

GRAPHICALPRACTICE
differently; perceptions change with experience; and perceptions
2The extensive literature is summarized
are context-dependent.2 Particularly disheartening is the securely
inMichael Macdonald-Ross,“How
Numbers Are Shown: A Review of
established finding that the reported perception of something as
ResearchonthePresentationofQuan
clear and simple as line length depends on the context and what
titative Data in Texts,Audio-Visual
CommunicationReview,25(1977),359
other people have already said about the lines.3
409. In particular, H. J. Meihoefer finds
Misperception and miscommunication are certainly not special
great variability among perceivers; see
to statistical graphics,
"The Utility of the Circle as an Effective
Cartographic Symbol," Canadian Car-
tographer, 6 (1969), 105-117; and "The
Visual Perception of the Circle in The-
matic Maps: Experimental Results,
ibid., 10 (1973), 63-84.
3S. E. Asch, "Studies of Independence
and Submission to Group Pressure. A
Minority of One Against a Unanimous
Majority, Psychological Monographs
(1956), 70.
Drawing by CEM; copyright 1961,
The New Yorker.
but what is a poor designer to do? A different graphic for each
perceiver in each context? Or designs that correct for the visual
transformations of the average perceiver participating in the aver-
age psychological experiment?
One satisfactory answer to these questions is to use a table to show
the numbers. Tables usually outperform graphics in reporting on
small data sets of 2o numbers or less. The special power of graphics
comes in the display of large data sets.
At any rate, given the perceptual difficulties, the best we can
hope for is some uniformity in graphics (if not in the perceivers)
and some assurance that perceivers have a fair chance of getting
the numbers right. Two principles lead toward these goals and, in
consequence, enhance graphical integrity:
The representation of numbers, as physically
measured on the surface of the graphic itself,
should be directly proportional to the numerical
quantities represented.
Clear, detailed, and thorough labeling should be
used to defeat graphical distortion and ambi-
guity. Write out explanations of the data on the
graphic itself. Label important events in the data.


## стр. 54

GRAPHICALINTEGRITY
 $7
Violations of the first principle constitute one form of graphic
misrepresentation, measured by the
size of effect shown in graphic
Lie Factor --
size of effect in data
If the Lie Factor is equal to one, then the graphic might be doing
a reasonable job of accurately representing the underlying num-
bers. Lie Factors greater than 1.os or less than .9s indicate sub-
stantial distortion, far beyond minor inaccuracies in plotting.
The logarithm of the Lie Factor can be taken in order to compare
overstating (log LF > O) with understating (log LF < O) errors. In
practice almost all distortions involve overstating, and Lie Factors of
two to five are not uncommon.
Here is an extreme example. A newspaper reported that the
U.S. Congress and the Department of Transportation had set a
series of fuel economy standards to be met by automobile manu-
facturers, beginning with 18 miles per gallon in 1978 and moving
in steps up to 27.s by 1985, an increase of s3 percent:
27.5 - 18.0
× 100 = 53%
18.0
These standards and the dates for their attainment were shown:
This line, representing 18 miles per
gallon in 1978, is 0.6 inches long.
1978
181920
79
Fuel Economy Standards for Autos
08.
81
22
Set byCongressandsupplementedbytheTransportation
24
82
Department.Inmilespergallon.
26
83
27
'84
27/2
85
This line, representing 27.5 miles per
gallon in 198s, is 5.3 inches long.
New York Times, August 9, 1978, p. D-2.


## стр. 55

$8
GRAPHICALPRACTICE
The magnitude of the change from 1978 to 198s is shown in the
graph by the relative lengths of the two lines:
5.3 - 0.6
X 100 = 783%
0.6
Thus the numerical change of s3 percent is presented by some
lines that changed 783 percent, yielding
783
Lie Factor :
14.8
53
which is too big.
The display also has several peculiarities of perspective:
: On most roads the future is in front of us, toward the horizon,
and the present is at our feet. This display reverses the conven-
tion so as to exaggerate the severity of the mileage standards.
. Oddly enough, the dates on the left remain a constant size on
the page even as they move along with the road toward the
horizon.
. The numbers on the right, as well as the width of the road
itself, are shrinking because of two simultaneous effects: the
change in the values portrayed and the change due to perspec-
tive. Viewers have no chance of separating the two.
It is easy enough to decorate these data without lying:
REQUIREDFUELECONOMY STANDARDS:
NEWCARSBUILTFROM1978TO1985
27
27.5
26
24
22
20
18
19
19.1 mpg, expected
.average for all cars
on road, 1985
13.7mpg,average
for all cars on
road, 1978


## стр. 56

GRAPHICALINTEGRITY
59
The non-lying version, in addition, puts the data in a context by
comparing the new car standards with the mileage achieved by
the mix of cars actually on the road. Also revealed is a side of the
data disguised and mispresented in the original display: the fuel
economy standards require gradual improvement at start-up,
followed by a doubled rate from 198o to 1983, and fattening out
after that.
Sometimes decoration can help editorialize about the substance
of the graphic. But it is wrong to distort the data measures--the
ink locating values of numbers-in order to make an editorial
comment or fit a decorative scheme. It is also a sure sign of the
Graphical Hack at work. Here are many decorations but no lies:
REQUIREDFUELECONOMYSTANDARDS:
NEWCARSBUILTFROM1978TO1985
27 27.5
19
20
18
19.1mpg,expected
averageforallcars
onroad,1985
13.7mpgarae
forall cars on
road, 1978
19781979198019811982198319841985


## стр. 57

60
GRAPHICALPRACTICE
Design and Data Variation
Each part of a graphic generates visual expectations about its other
parts and, in the economy of graphical perception, these expec-
tations often determine what the eye sees. Deception results from
the incorrect extrapolation of visual expectations generated at one
place on the graphic to other places.
A scale moving in regular intervals, for example, is expected
to continue its march to the very end in a consistent fashion, with-
out the muddling or trickery of non-uniform changes. Here an
irregular scale is used to concoct a pseudo-decline. The first seven
increments on the horizontal scale are ten years long, masking
the rightmost interval of four years. Consequently the conspicuous
feature of the graphic is the apparent fall of curves at the right,
particularly the decline in prizes won by people from the United
States (the heavy, dark line) in the most recent period. This effect
results solely from design variation. It is a big lie, since in reality
(and even in extrapolation, scaling up each end-point by 2.5 to
take the four years' worth of data up to a comparable decade),
National Science Foundation, Science
the U.S. curve turned sharply upward in the post-197o interval.
Indicators, 1974 (Washington, D.C.,
A correction, with the actual data for 1971-8o, is at the right:
1976), p. 15.
Nobel Prizes Awarded in Science,
Nobel Prizes Awarded in Science,
forSelectedCountries,1901-1974
for Selected Countries,1901-1980
(Number of Prizes)
(Number of Prizes)
30
30
25
25
United States
United States
20
20
15
15
United Kingdom
United Kingdom
Germany
10
10
Germany
U.S.S.R.
U.S.S.R.
France
France
1901-
1911-
1921-
1931-
1941-
1951-
1961- 1971-
1901-
1911-
1921-
1931-
1941-
1951-
1961-
1971-
1910
1920
1930
1940
1950
1960
1970 1974
1910
1920
1930
1940
1950
1960
1970
1980


## стр. 58

GRAPHICALINTEGRITY
61
The confounding of design variation with data variation over the
surface of a graphic leads to ambiguity and deception, for the eye
may mix up changes in the design with changes in the data. A
steady canvas makes for a clearer picture. The principle is, then:
Show data variation, not design variation.
Design variation corrupts this display:
Oct. 1,2.691%
OPEC OilPrices:After18
increase
Months ofStability,Prices Are
July 1, 2.294%
$14.54
Due to Rise Again
increase
April1,3.809%
$14.16
Dollars per barrel
increase
Jan.1.5%
$13.84
increase
$13.34
$12—
10—
Quarterly
New York Times, December 19, 1978,
P. D-7.
6-
Yearly
4-
'73'74'75"76'77'78
1979
April to
Jan.to
July to
Oct to
Sept.
March
June
Dec.
The New York Times/Dec. 19, 1978
Five different vertical scales show the price:
During this time
one vertical inch equals
1973-1978
$8.00
January-March 1979
$4.73
April-june 1979
$4.37
July-September 1979
$4.16
October-December 1979
$3.92
And two different horizontal scales show the passage of time:
During this time
one horizontal inch equals
1973-1978
3.8 years
1979
0.57 years
As the two scales shift simultaneously, the distortion takes on
multiplicative force. On the left of the graph, a price of $1o for
one year is represented by o.31 square inches; on the right side,
by 4.69 square inches. Thus exactly the same quantity is 4.69/0.31
=15.1 times larger depending upon where it happens to fall on
the surface of the graphic. That is design variation.


## стр. 59

62
GRAPHICALPRACTICE
Design variation infected similar graphics in other publications.
Here an increase of 454 percent is depicted as an increase of 4,280
percent, for a Lie Factor of 9.4:
INTHEBARREL.
Price per bbl. of
lightcrude,leaving
Saudi Arabia
on Jan. 1
April1
$14.55
$13.34
Time, April 9, 1979, P. 57.
$12.70
76
1977
75
1978
And an increase of 708 percent is shown as 6,700 percent, for a
Lie Factor of 9.5:
OPECprices
OPEC Benchmark Prices
1970-1979
$14.54
$12.70
$13.34
13
(prices froren)
$12.09
12
(Mgrch 1974--
Dollors per borrel
511.51
$6'01S
$10.46
10
(Oct, 1973
payoBuoqwejoor
MiddleEost wor
$301
2.18
Washington Post, March 28, 1979, P.
A-18.
1990 1091 192 193
1974
1977:78
1977
1979
1976
1979
All these accounts of oil prices made a second error, by showing
the price of oil in inflated (current) dollars. The 1972 dollar was
worth much more than the 1979 dollar. Thus in sweeping from


## стр. 60

GRAPHICALINTEGRITY
63
left to right over the surface of the graphic, the vertical scale in
Soft touch
500
effect changes--design variation--because the value of money
OECD area, 1972 : 100
changes over the years shown. The only way to think clearly about
450
money over time is to make comparisons using infation-adjusted
400
units of money. Several distinguished graphic designers did ex-
Nominai priceof
imported oi*
350
press the price in real dollars--and they also avoided other sources
300
Reai price of
of design variation. The stars were Business Week, the Sunday
imported oil*
250
Times (London), and The Economist.
200
Real price of energy
150
to final users
100
700
The price of crude oil
Ratio of energyuse to gdp
600
50
1972
75
76
77
74
78
500
1972 = 100
400
NOMINAL
The Economist, December 29, 1979, P.41.
300
Sunday Times (London), December 16,
1979,P.54.
'REAL'
200
Business Week, April 9, 1979, p. 99.
The real price of oil
100
is soaring again...
1972
fi.
'76
78
1979
Crude oil price
adjusted for inflation
In the graphic we saw first, the two sources of design variation
covered up an intriguing, non-obvious aspect of the data: in the
four years prior to the 1979-198o increases, the real price of oil had
declined. Busy with decoration, the graphic had missed the news.
OPEc OilPrices:After18
Oc 1,2.691%
Months of Stability,Prices Are
MY1,2296%
Due to Rise Again
$14.54
$14.16
61
164
67
70
73
Dollars per barrel
76
79
$13.84
Jm1.5%
Dollarsperbbl.(1972dollars)
Est.
$13.34
S12—
10-
Quarterly
1979


## стр. 61

Mille
300,
End fAmerrcan wa
280
250
BRITAINfomtheREVOLUTION
240
totheCndFiheMaruith
230
AMERICA
220
210
200,
190
280
eginnurg
160
150
140
the
120
Acceprongfge
cce/zonf
110
100
panish
90
60
02
60
40
30
20
1688
74
1701
1727
173g
174877551962
1775
1784
The Divisions at the Bottom are Years &cthase om the Right hand Money.


## стр. 62

GRAPHICALINTEGRITY
65
The Case of Skyrocketing Government Spending
Probably the most frequently printed graphic, other than the daily
weather map and stock-market trend line, is the display of gov-
ernment spending and debt over the years. These arrays nearly
always create the impression that spending and debt are rapidly
increasing.
As usual, Playfair was the first, publishing this finely designed
folly"' of the British government policy of financing its colonial
wars through debt, it is surely the first skyrocketing government
debt chart, beginning the now 20o-year history of such displays.
This is one of the few Playfairs that is taller than wide; less than
one-tenth of all his graphics (about 90, drawn during 35 years of
work) are longer on the vertical. The tall shape here serves to
emphasize the picture of rapid growth. The money figures are
not adjusted for inffation.
But Playfair had the integrity to show an alternative version a
few pages later in The Commercial and Political Atlas. The interest on
the national debt was plotted on a broad horizontal scale, dimin-
ishing the skyrocket effect. And, furthermore, “This is in real and
not in nominal millions"' (page 129):
Interest of the NATIONAL DEBT firom the Revolution.
18
15
INTERESTOF NATIONAL DEBT.
1688
1797
1709
1756
1702
1776
1701
3784
The Bottom line is Years those on the Right hand Millions gf Pounds.


## стр. 63

66
GRAPHICALPRACTICE
Although Playfair deflated money units over time in his work of
Morris Fiorina, Congress: Keystone of the
1786, the matter has proved difficult for many, eluding even mod-
Washington Establishment (New Haven,
1977), p. 92.
ern scholars. This display helps its political point along by failing
to discount for inflation and population growth and by using a
tall and thin shape (the area covered by the data is 2.7 times taller
than wide):
Figure_A3. The Growth of Government: Federal Spending in Se-
lected Domestic Areas
Billions
of Dollars
$80
Defense
70
60
50
Income Security
30
20
Health
10
Veterans
Education
1940
OS61
1960
1970
Let us look, in detail, at another graphic on government spending:
$10.7
$10.8
New York State
Total Budget Expenditures and
$9.7
Aid to Localities In billions of dollars
$8.5
Fiscal 1966-1976
$7.8
$7.4
$6.7
$6.2
$5.5
$4.6
$4.0
Total Budget --
Total Aid to
Localities*
*Varying from a low
of 56.7 percent of
the total in 1970-71
New York Times, February 1, 1976, p.
to a high of 60.7
'67-
69-
74-
76
1966-
70-
71-
73-
percent in 1972-73
76-
75
IV-6.
68
74
'67
69.
70
71
Estimated
Recommended


## стр. 64

GRAPHICALINTEGRITY
67
Despite the appearance created by the hyperactive design, the state
budget actually did not increase during the last nine years shown.
To generate the thoroughly false impression of a substantial and
continuous increase in spending, the chart deploys several visual
These three parallelepipeds have been
and statistical tricks-all working in the same direction, to exag-
placed on an optical plane in front
of the other eight, creating the image
gerate the growth in the budget. These graphical gimmicks:
that the newer budgets tower over the
older ones.
$10.7
$10.8
$9.7
$8.5/
This cluster of type emphasizes and
$7.8
$7.4
stretches out the low value for 1966-
$6.7
1967, encouraging the impression that
$6.2
recentyears haveshot upfrom a small,
$5.5
stable base. Horizontal arrows provide
$4.6
similaremphasis.
$4.0
Total Budget --
Total Aid to
Localities*
*Varying from a low
of 56.7 percent of
the total in 1970-71
to a high of 60.7
percent in 1972-73
1966
'67-
'68-
69-
'70-
71-
73-
72-
'67
89.
69
70
72
73
74
This squeezed-down block of type
Estimated Recommended
contributes to an image of small,
Arrows pointing straight up emphasize
squeezed-down budgets back in the
recent growth. Compare with horizontal
good old days.
arrows at left.
Leaving behind the distortion in the chartjunk heap at the left
yields a calmer view:


## стр. 65

68
GRAPHICALPRACTICE
Two statistical lapses also bias the chart. First, during the years
$10.7
NewYork State
$10.8
Total Budget Expenditures and
shown, the state's population increased by 1.7 million people, or
$9.7
Aid to Localities In ilions of dollars
1o percent. Part of the budget growth simply paralleled population
Fiscal 1966-1976
$7.4
$7.8
growth. Second, the period was a time of substantial inflation;
$6.7
$6.2
those goods and services that cost state and local governments
$5.5
$4.6
$1.0o to purchase in 1967 cost $2.03 in 1977. By not deflating, the
Total Budget
graphic mixes up changes in the value of money with changes in
Total Aid to
the budget.
Localities"
ngfromak
Application of arithmetic makes it possible to take population
 total in 1970-71
perceratin 1972-73
to ahigh of 80.7
and infation into account. Computing expenditures in constant
Ertinatod
(real) dollars per capita reveals a quite different--and far more
neoded
accurate-picture:
Per capita
budget expenditures,
in constant dollars
$400
$380
$360
$340
$320
$300
1967  1968  1969 1970 1971  1972  1973 1974 1975 1976 1977
Thus, in terms of real spending per capita, the state budget in-
creased by about 20 percent from 1967 to 1970 and remained
relatively constant from 1970 through 1976. And the 1977 budget
represents a substantial decline in expenditures. That is the real news
story of these data, and it was completely missed by the Graph of
the Magical Parallelepipeds. Of course no small set of numbers is
going to capture the complexities of a large budget-but, at any
rate, why tell lies?
The principle:
In time-series displays of money, defated and
standardized units of monetary measurement are
nearly always better than nominal units.


## стр. 66

GRAPHICALINTEGRITY
Visual Area and Numerical Measure
Another way to confuse data variation with design variation is to use
areas to show one-dimensional data:
Accroissement de nos
11.610
exportations d'autos
1927-1929
8.217
2.829
6.646
2352
2.832
2.585
2.248
6961
1894
1.934
L243
R. Satet, Les Graphiques (Paris, 1932),
P. 12.
Maroc
Tunisie
Indochine
Algerie
And here is the incredible shrinking doctor, with a Lie Factor of
2.8, not counting the additional exaggeration from the overlaid
perspective and the incorrect horizontal spacing of the data:
THE SHRINKING FAMILY DOCTOR
In California
Percentageof DoctorsDevoted SolelytoFamilyPractice
1975
1964
1990
27%
16.0%
12.0 %
1: 4,232
6,212
1: 3,167
6.694
Los Angeles Times, August 5,1979,P.3.
1: 2,247 RATIO TO POPULATION
8.023 Doctors


## стр. 67

70
GRAPHICALPRACTICE
Many published efforts using areas to show magnitudes make
the elementary mistake of varying both dimensions simultaneously
in response to changes in one-dimensional data. Typical is the
shrinking dollar fallacy. To depict the rate of inflation, graphs
show currency shrinking on two dimensions, even though the
value of money is one-dimensional. Here is one of hundreds of
such charts:
143013638
Washington Post, October 25, 1978, p. 1.
E14301:633
1958.EISENHOWER:$1.00
TIEENTEDSTATESOFAMERIG
E143n*-33
DNEHOHA
1953KENNEDY:94c
THEUNREDSLAESOFAERICA
E130136
E143013636
1968-JOHNSON:83c
THRENITEDSTXTESOPAMERI:
Purchasing
Power
of the
Diminishing
1973-NIXON:64c
Dollar
Source:LaborDepartment
1978CARTER:44
(August)
If the area of the dollar is accurately to reflect its purchasing power,
then the 1978 dollar should be about twice as big as that shown.


## стр. 68

GRAPHICALINTEGRITY
71
There are considerable ambiguities in how people perceive a two-
dimensional surface and then convert that perception into a one-
IN THEBARREL.
Price perbbl.of
dimensional number. Changes in physical area on the surface of a
lightcrudeleaving
Saudi Arabia
graphic do not reliably produce appropriately proportional changes
onJan.1
April1
$14.55
in perceived areas. The problem is all the worse when the areas
$13.34
are tricked up into. three dimensions:
By surface area, the Lie Factor for this graphic is 9.4. But, if one
takes the barrel metaphor seriously and assumes that the volume of
the barrels represents the price change, then the volume from 1973
76
1977
1978
454 percent, for a Lie Factor of 59.4, which is a record.
Similarly, a three-dimensional representation puffing up
one-dimensional data:
1,686
1.267
1981
New York Times, January 27, 1981,
980
p. D-1.
Conclusion: The use of two (or three) varying dimensions to
show one-dimensional data is a weak and inefficient technique,
capable of handling only very small data sets, often with error in
design and ambiguity in perception. These designs cause so many
problems that they should be avoided:
The number of information-carrying (variable)
dimensions depicted should not exceed the
number of dimensions in the data.


## стр. 69

CASSE POSTALI DI RISPARMIO ITALIANE
Numero dei Libretti. Libretto medio e Deposito totale
al fine di ogni mese
MARZO
Credito dei Depositarti
L853092.109
Librettt382042
NO
100.000
200.000
300.000
400.000
SETTEMBRE
This multivariate history of the Italian post office uses two di-
mensions in a way nearly consistent with this principle, with the
number of postal savings books issued and the average size of
deposits multiplying up to total deposits at the end of each month
Antonio Gabaglio, Teoria Generale della
from 1876 to 1881.
Statistica (Milan, second edition, 1888).


## стр. 70

GRAPHICALINTEGRITY
But Playfair's circles, an early use of area to show magnitude,
are not consistent with the principle, since the one-dimensional
STATISTICALHARTShegthe
Citniesar Surope that ar orhmve been CAPITAES
OfEMPIREs.hINGDOMS.orREPt'BiiCS,ReprerentedmtheOviererehei-Populaten
LONDON
Conftantinople
Naples
Inlabilants
Inhabitants
Inhabitunis
Inkabitands
1700.000
900.00
Pubihota thedetdirnr.
Perhaps graphics that border on cartoons should be exempt
Scientific American Reference Book (New
from the principle. We certainly would not want to forgo the
York, 1909), p. 280.
4,340 pound chicken:
33Tons


## стр. 71

74
GRAPHICALPRACTICE
Context is Essential for Graphical Integrity
To be truthful and revealing, data graphics must bear on the ques-
tion at the heart of quantitative thinking: “"Compared to what?"'
The emaciated, data-thin design should always provoke suspicion,
for graphics often lie by omission, leaving out data sufficient for
comparisons. The principle:
Graphics must not quote data out of context.
Nearly all the important questions are left unanswered by this
display:
Before stricter
325
ConnecticutTrafficDeaths,
enforcement
Before (195s) and After (19s6)
Stricter Enforcement by the Police
Against Cars Exceeding Speed limit
300
Afterstricter
enforcement
275
1955
1956
A few more data points add immensely to the account:
325
Connecticut Traffic Deaths,
1951-1959
300
275
250
225
1951
1953
1955
1957
1959


## стр. 72

GRAPHICALINTEGRITY
Imagine the very different interpretations other possible time-
paths surrounding the 1955-19s6 change would have:
Comparisons with adjacent states give a still better context, reveal-
ing it was not only Connecticut that enjoyed a decline in traffic
fatalities in the year of the crackdown on speeding:
Traffic Deaths per 100,000
Persons in Connecticut,
16
Massachusetts, Rhode Island,
and New York, 1951-1959
14
New York
12
Massachusetts
10
Connecticut
Rhode Island
Donald T. Campbell and H. Laurence
Ross,“TheConnecticutCrackdownon
Speeding: Time Series Data in Quasi-
Experimental Analysis,"in Edward R.
Tufte, ed., The Quantitative Analysis of
Social Problems (Reading,Mass., 1970),
1953
1951
1955
1957
1959
110-125.


## стр. 73

76
GRAPHICAL PRACTICE
Conclusion
Lying graphics cheapen the graphical art everywhere. Since the
lies often show up in news reports, millions of images are printed.
When a chart on television lies, it lies tens of millions of times
over; when a New York Times chart lies, it lies 9oo,ooo times over
to a great many important and infuential readers. The lies are told
about the major issues of public policy-- the government budget,
medical care, prices, and fuel economy standards, for example.
The lies are systematic and quite predictable, nearly always exag-
gerating the rate of recent change.
The main defense of the lying graphic is . . . “Well, at least it
was approximately correct, we were just trying to show the gen-
eral direction of change."' But many of the deceptive displays we
saw in this chapter involved fifteenfold lies, too large to be de-
scribed as approximately correct. And in several cases the graphics
were not even approximately correct by the most lax of standards,
since they falsified the real news in the data. It is the special char-
acter of numbers that they have a magnitude as well as an order;
numbers measure quantity. Graphics can display the quantitative
size of changes as well as their direction. The standard of getting
only the direction and not the magnitude right is the philosophy
that informs the Pravda School of Ordinal Graphics. There, every
chart has a crystal clear direction coupled with fantasy magnitudes.
537
514
19821
279
(nNAH)
24
1981r.
1970
1940r
1922r
Pravda,May24,1982,p.2.


## стр. 74

GRAPHICALINTEGRITY
77
A second defense of the lying graphic is that, although the de-
sign itself lies, the actual numbers are printed on the graphic for
those picky folks who want to know the correct size of the effects
displayed. It is as if not lying in one place justified fifteenfold lies
elsewhere. Few writers would work under such a modest standard
of integrity, and graphic designers should not either.
Graphical integrity is more likely to result if these six principles
are followed:
The representation of numbers, as physically measured on the
surface of the graphic itself, should be directly proportional to
the numerical quantities represented.
Clear, detailed, and thorough labeling should be used to defeat
graphical distortion and ambiguity. Write out explanations of
the data on the graphic itself. Label important events in the data.
Show data variation, not design variation.
In time-series displays of money, deflated and standardized units
of monetary measurement are nearly always better than nominal
units.
The number of information-carrying (variable) dimensions
depicted should not exceed the number of dimensions in the
data.
Graphics must not quote data out of context.


## стр. 75

Sources of Graphical Integrity and Sophistication
Why do artists draw graphics that lie? Why do the world's major
1 "It is difficult to know why these same
newspapers and magazines publish them?1
errors are being repeated. In Playfair's
original work these kinds of mistakes
Although bias and stereotyping are the origin of more than a
were not made; moreover, these errors
few graphical distortions, the primary causes of inept graphical
were not as widespread in the 193o s as
they are now. Perhaps the reason is an
work are to be found in the skills, attitudes, and organizational
increase in the perceived need for graphs
structure prevailing among those who design and edit statistical
without a concomitant increase in
graphics.
trainingintheir construction.Evidence
gathered by the committee on graphics
of theAmericanStatistical Association
indicates that formal training in graphic
Lack of Quantitative Skills of Professional Artists
presentation has had a marked decline
at all levels of education overthelast
Lurking behind the inept graphic is a lack of judgment about quan-
few decades."Howard Wainer,“"Mak-
titative evidence. Nearly all those who produce graphics for mass
ing Newspaper Graphs Fit to Print," in
Paul A. Kolers, et al., eds. Processing of
publication are trained exclusively in the fine arts and have had
Visible Language 2 (New York, 1980),
little experience with the analysis of data. Such experience is essen-
p. 139.
tial for achieving precision and grace in the presence of statistics,
but even textbooks of graphical design are silent on how to think
about numbers. Illustrators too often see their work as an exclu-
“"style' combine regularly in all possible permutations, a Big Think
jargon for the small task of constructing a time-series a few data
points long. Those who get ahead are those who beautify data,
never mind statistical integrity.
The Doctrine That Statistical Data Are Boring
Inept graphics also flourish because many graphic artists believe
that statistics are boring and tedious. It then follows that decorated
graphics must pep up, animate, and all too often exaggerate what
evidence there is in the data. For example:
: Time's first full-time chart specialist, an art-school graduate,
says that in his work, “The challenge is to present statistics as
a visual idea rather than a tedious parade of numbers."2
2 Time, February 11, 1980, P. 3.
: The opening sentence of the chapter on statistical charts in Jan
White's Graphic Idea Notebook: “"Why are statistics so boring?'
Sample illustrations supposedly reveal “Dry statistics turned


## стр. 76

80
GRAPHICAL PRACTICE
into symbolic graphics" and “Plain statistics embellished or
3JanV.White,Graphic Idea Notebook
humanized with pictures."3
(New York, 1980), Pp. 148, 165.
: A fine book on graphics, Herdeg's Graphis/Diagrams, is described
by its publisher: “ An international review demonstrating con-
vincingly that statistical and diagrammatic graphics do not
necessarily have to be dull."4
4 Walter Herdeg, ed., Graphis/Diagrams
(Zurich, 1976).
The doctrine of boring data serves political ends, helping to
advance certain interests over others in bureaucratic struggles for
control of a publication's resources. For if the numbers are dull
dull dull, then an artist, indeed many artists, indeed an Art De-
partment and an Art Director are required to animate the data,
lest the eyes of the audience glaze over. Thus the doctrine encour-
ages placing data graphics under control of artists rather than in
the hands of those who write the words and know the substance.
As the art bureaucracy grows, style replaces content. And the word
people, having lost space in the publication to data decorators,
console themselves with thoughts that statistics are really rather
tedious anyway.
If the statistics are boring, then you've got the. wrong numbers.
Finding the right numbers requires as much specialized skill-
statistical skill-and hard work as creating a beautiful design or
covering a complex news story.
The Doctrine That Graphics Are Only for the
Unsophisticated Reader
Many believe that graphical displays should divert and entertain
those in the audience who find the words in the text too difficult.
For example:
• Consumer Reports describes the design of their new consumer
sional staff produced an article about sugar that was longer on
graphics than on information. We had feared children might be
overwhelmed by too many facts."5
5Consumer Reports, 45 (July 1980), 408.
: An art director with overall responsibility for the design of
images) said that graphics are intended more to lure the reader's
attention away from the advertising than to explain the news
6Louis Silverstein, "Graphics at the New
York Times," presentation at the First
in any detail. "Unlike the advertisements," he said, “at least
General Conference on Social Graphics,
we don't put naked women in our graphics."6
Leesburg, Virginia, October 23, 1978.


## стр. 77

SOURCESOFINTEGRITYANDSOPHISTICATION
81
: A news director at a national television network said that
7Interview with author, July 1980.
explain it, don't use it."7
This kind of graphical thinking leads to
The Company Cafeteria was used by 9
Out-of10
Employees during the Fiscal Year 1949
MaryEleanor Spear,Charting Statistics
100%
(New York, 1952), p. 5, who appro-
priately describes this as an “unnecessary
SOUrCe:COMPANY REPORTS
chart."
The Consequences
What E. B. White said of'writing is also true of statistical graphics:
"No one can write decently who is distrustful of the reader's
intelligence, or whose attitude is patronizing."8 Contempt for
8In WilliamStrunk,Jr.,andE.B.White,
graphics and their audience, along with the lack of quantitative
The Elements of Style (New York, 1959),
skills among illustrators, has deadly consequences for graphical
p. 70.
work: over-decorated and simplistic designs, tiny data sets, and
big lies.
Like censorship, these constraints on graphical design lead to
New York Times, June 16, 1980, P. A-18.
elliptical and eccentric communication. In seeking to avoid
AllenD.Manvel,"Taxation and Eco-
the subtleties of the scatterplot, artists drew up these convoluted
nomic Growth,' Taxation with Repre-
specimens, forcing bivariate data into a univariate design:
sentation Newsletter, 9 (June 1980),P.3.
COMPARATIVETAXLOADS ANDECONOMICGROWTHRATES
CheSew orkEimes
INTHEFIFTEENLARGESTOECDCOUNTRIES
CBSNEWSPoll
Views ontheEconomy InfluenceCarterSupport
cvoters seyingthatthelrfinanclal situation ls worsethana year ago
rcentageoDo
aticprimaryvotewonbyCarter
N.H.
Callf.
Wis.
Ohio
N.Y.
Mass.
Pa.
N.J.


## стр. 78

82
GRAPHICALPRACTICE
But beyond reviewing a few examples, let us look more sys-
9Clara Francis Bamberger,“"Interpre
tematically at the level of graphical sophistication prevailing at
tation of Graphs at the Elementary
Schooi Level, Catholic University of
different publications. In order to make comparisons among a
America Educational Research Monographs,
variety of newspapers, magazines, scientific journals, and books,
13 (May 1942). Additional data from
I have compiled a rough measure of graphical sophistication--the
textbooksandstandardizedtestsare
presented shortly.
share of a publication's graphics that are relational. Such a design
links two or more variables but is not a time-series or a map.
10 A variety of measures of graphical
Relational graphics are essential to competent statistical analysis
intelligence and com plexity are possible
since they confront statements about cause and effect with evi-
and another,data density, is discussed in
Chapter 8.
dence, showing how one variable affects another. The design idea
is a simple one, although not quite as simple as the bar chart, time-
series plot, or data map. Relational graphics have been used since
176s and are printed billions of times and ways every year; and
ACZECHOSLOVAKIAAFRANCEOGERMANY
there is evidence that twelve-year-old children understand the
GREECE
ISRAEL
UNITED STATES
design.9
-PragueMunich
Bastia
Athens
All these graphics count as sophisticated by our hardly
Brno2Brooklyn
NetanyaJerusalem
Safed
demanding measure:10
NewHaven
Corte
traklion
O ltea
産莱别俪格指数(1965/1955)
180
100
10,000
000001,000,000
160
.建設業
林業
Pace of City Life Found
140
卸小壳
120
公共事業
2.8FeetperSecondFaster
100
By BOYCE RENSBERGER
数造業
Thepace of life in big
80
cities is faster than it is in
small towns-about 2.8 feet
140160180200220240260280
per second faster, according
1就業者当"）美質纯生産额(1965/1955)
to a study by a Princeton
University psychologist and
his wife, who is an anthro.
pologist.
%2
By measuringhowfast
people walk along the main
日本
streets of municipalities of
10
varying sizes, they have con-
滑成長率
firmedwhat mostpeople
have sensed informally.The
bigger the city, the faster its
inhabitants walk.
They found, for example,
that on Flatbush Avenue in
Brooklyn,people walk at a
a little slower than their
counterparts on Wenceslas
Square in Prague, who bustle
1618 20 22 2426 2830 3234%
In contrast to Brooklyn and
設投资比率
Prague, both of which have
population of more thana
million,the 365 citizens of
Psychro, Greece,amble along
at 2.7 feet per second and the
feet per second.
The frequency of use of relational designs was counted for
New York Times, February 29, 1976,
randomly selected issues from 1974 to 198o of each of 15 news
p. 46.
publications. A total of about 4,ooo graphics were examined in
sampled issues. Scaling up the observed data by the frequency and
circulation of the publication indicates that the sample represents a
Isao Sato and Miyohei Shinohara, New
Politics and Economics (Tokyo, 1974), p.
population of 25o to 3oo billion printed graphical images.
113; a Japanese high school textbook.


## стр. 79

SOURCES OFINTEGRITY AND SOPHISTICATION
83
Table 1 shows the results, ranking the 15 news publications by
graphical sophistication. Seven of the papers, from Pravda to the
Wall Street Journal, produced no relational graphics among those
sampled and usually limited themselves to time-series. Other papers
published more advanced graphics: the Japanese Asahi (a mass cir-
culation daily), Akahata ("Red Flag,' a Communist party paper
that appears, from the data, to have employed a sophisticated and
talented graphical designer in 1979), and Nihon Keizai (a financial
daily), as well as Der Spiegel and The Economist. Although none
reached the level of sophistication found in displays of scientific
data (a random sample of 220 graphics from Science 1978-1980 had
42 percent of relational design), it is clear that some graphical
intelligence is possible in news work, at least in Japan and at a few
European weeklies.
Table 1
Graphical Sophistication, World Press, 1974-1980
Percentage of statistical
graphics based on more
Number of
than one variable, but not
 graphics in
a time-series or a map
sample
9.3%
Akahata ("Red Flag") (Japan, daily,
202
circulation 30,000)
7.6%
Asahi Shimbun (Japan, daily, 8,000,000)
119
5.7%
Der Spiegel (Germany, weekly, 1,000,000)
454
The Economist (Britain, weekly, 170,000)
2.0%
342
1.7%
Nihon Keizai Shimbun (Japan, daily
297
financial paper, 1,700,000)
0.7%
Le Monde (French, daily, 440,000)
144
Business Week (U.S., weekly, 800,000)
0.6%
726
New York Tinnes (U.S., daily, 900,000;
0.5%
422
Sunday, 1,500,000)
0.0%
Pravda (USSR, daily, 10,500,000)
54
Frankfurter Allgemeine (Germany, daily,
0.0%
93
300,000)
0.0%
The Times (Britain, daily, 400,000)
107
0.0%
Washington Post (U.S., daily, 600,000;
121
Sunday, 800,000)
0.0%
Time (U.S., weekly, 4,300,000)
147
0.0%
Die Zeit (Germany, weekly, 300,000)
213
0.0%
Wall Street Journal (U.S., daily, 2,000,000)
449


## стр. 80

84
GRAPHICALPRACTICE
Japanese graphical distinction is consistent with that country's
11 Andrew H. Malcolm, “"Data-Loving
heavy use of statistical techniques in the workplace and extensive
Japanese Rejoice on Statistics Day," New
York Times, October 28,1977,p.A-1.
quantitative training, even in the early years of school:
. . no nation ranks higher in its collective passion for statistics.
In Japan, statistics are the subject of a holiday, local and national
conventions, awards ceremonies and nationwide statistical
collection and graph-drawing contests. “This year,"' said
Yoshiharu Takahashi, a Government statistician, “we had
almost 30,000 entries. Actually, we had 29,836."
Entries in the [children's] statistical graph contest were
screened three times by judges, who gave first prize this year
to the work of five 7-year-olds. Their graph creation, titled
“Mom, play with us more often," was the result of a survey
of 32 classmates on the frequency that mothers play with their
offspring and the reasons given for not doing so. . . . Other
children's work examined the frequency of family phone usage
and correlated the day's temperature with cicada singing.11
Note the relational design of the last children's graphic mentioned.
The five U.S. publications examined rank toward the bottom
of the world list, along with Pravda and a few European papers.
Note, in Table 1, the complete dominance of non-relational
designs at the lower-ranked newspapers and magazines. This is
unfortunate because the relational graphic, unlike the simpler
designs, is an explanatory graphic-surely a natural for news reporting
and analysis.
The statistical graphics found in college and even high school
textbooks are more sophisticated than those in news publications.
Indeed, grade school children may experience a greater density of
relational graphics than someone who reads only Business Week,
the New York Times, Time, the Wall Street Journal, and the Wash-
ington Post. Tables 2 and 3 record the graphical sophistication of
textbooks and of a variety of standardized educational tests.
A comparison between these data and Table 1 suggests that most
news publications outside of Japan operate at a pre-adult level of
intelligence in graphical design.12
12 Readers of news publications, particu-
larly the elite press, have considerable
educational and professional attainments,
with the resulting graphical skills. About
8o percent of the 1.5 million readers of
the Sunday New York Times attended
college, according to a 198o Times mar-
ket survey. The audience for statistical
graphics is smarter than many illustrators
believe.


## стр. 81

SOURCESOFINTEGRITYANDSOPHISTICATION
85
Table 2
Graphical Sophistication, College and High School Textbooks
Percentage of statistical
graphics based on more
than one variable, but not Number of
a time-series or a map
graphics
COLLEGE TEXTBOOKS:
82%
Medicine and public health: 11 articles in
17
Judith Tanur, et al., Statistics: A Guide to
the Unknown
68%
Introduction to Psychology, by Ernest
82
Hilgard, et al.
66%
General Chemistry, by Linus Pauling
53
47%
Life on Earth, by Edward Wilson, et al.
59
Weather, astronomy, engineering: 7
44%
articles in Tanur, Statistics: A Guide
to the Unknown
43%
Communication, work, education,
35
economics: 20 articles in Tanur,
Statistics: A Guide to the Unknown
42%
Political Behavior of the American
43
Electorate, by William H. Flanigan
and Nancy H. Zingale
16%
Economics, by Paul Samuelson
57
8%
Democracy in America, by Robert A. Dahl
25
0%
American Government, by James Q. Wilson
39
HIGHSCHOOLTEXTBOOKS:
77%
Chemical Principles, by William Masterton
27
and Emil Slowinski
48%
The Project Physics Course, by Harvard
33
Project Physics
27%
New Politics and Economics, by Isao Sato
22
and Miyohei Shinohara (Japanese)
18%
Biological Science: An Ecological Approach,
28
Biological Sciences Curriculum Study
5%
The American Economy, by Roy J.
132
Sampson, et al.
Sociology: The Study of Human
0%
Relationships, by LaVerne Thomas
and Robert Anderson
0%
New Ethics and Social Science, by
Yokichi Yajima, et al. (Japanese)
0%
Rise of the American Nation, by
39
Lewis Paul Todd and Merle Curti
0%
Magruder's American Government, revised
70
by William McClenaghan


## стр. 82

GRAPHICALPRACTICE
Table 3
Graphical Sophistication, Educational Tests
Percentage of statistical
graphics based on more
than one variable, but not Number of
a time-series or a map
graphics
100%
National universityentranceexaminations,
16
Japan, 1979 and 1980
48%
Review materials, Law School Admission
29
Test, United States 1975
Standardized tests for grade school, high
school, and college; United States, 1970s:*
67%
Science, 14 tests
64
41%
Arithmetic, mathematics, algebra, and
37
analytic geometry; 21 tests
24%
Social studies, history, and
49
government; 14 tests
General ability, 5 tests
21%
47
* Graphics collected in James R. Beniger, compiler, Selected Standardized Test Items
that Measure Ability with Graphics (Washington, D.C.: Bureau of Social Science
Research, 1975).
And so, just as there is a double standard of integrity at a good
many news publications-one for words, another for graphics-
so there is a double standard of sophistication. The statistical
graphics are stupid; the prose is often serious and sometimes even
demanding of expertise, as can be seen in these sentences from a
single issue of the New York Times:
Recycling petrodollars may postpone the day of reckoning, but its effects would
soon become intolerable without a steady depreciation in their purchasing
power. Floating rates of exchange cannot restore even a semblance of
equilibrium.
Numerous facets of the performance seem decidedly unfashionable if not
downright eccentric: the square-toed instrumental phrasing and the frequent
plodding tempos in the arias, the Romanticized treatment of the chorales, the
generous retards at every cadence, the often intrusively elaborate continuo
improvisations and an inconsistent attitude toward expression which ranges
from heaving Mahlerian emphases to mechanical literalism.
The Court shows no sign of retreating from its view that a state government
damages for past violations.
And Dr. Garth Graham, a medical director with Smithkline Corp., makers of
Thorazine, noted that neuroleptics produce no euphoria, and are therefore
unlikely to be abused by patients with a history of drug or alcohol dependence.
"They are, if anything, dysphorogenic," Dr. Graham said.


## стр. 83

SOURCESOFINTEGRITYANDSOPHISTICATION
87
Conclusion
The conditions under which many data graphics are produced--
the lack of substantive and quantitative skills of the illustrators,
dislike of quantitative evidence, and contempt for the intelligence
of the audience-guarantee graphic mediocrity. These conditions
engender graphics that (1) lie; (2) employ only the simplest designs,
often unstandardized time-series based on a small handful of
data points; and (3) miss the real news actually in the data.
It wastes the tremendous communicative power of graphics to
use them merely to decorate a few numbers. Moreover, much of
the world these days is observed and assessed quantitatively-and
well-designed graphics are far more effective than words in
showing such observations.
How can graphic mediocrity be remedied?
Surely there is something to be said for rejecting once and for
all the doctrines that data graphics are for the unintelligent and
that statistics are boring. These doctrines blame the victims (the
audience and the data) rather than the perpetrators.
Graphical competence demands three quite different skills: the
substantive, statistical, and artistic. Yet now most graphical work,
particularly at news publications, is under the direction of but a
single expertise-the artistic. Allowing artist-illustrators to control
the design and content of statistical graphics is almost like allowing
typographers to control the content, style, and editing of prose.
Substantive and quantitative expertise must also participate in the
design of data graphics, at least if statistical integrity and graphical
sophistication are to be achieved.


## стр. 84

PART I
Theory of Data Graphics


## стр. 85

Everyone spoke of an information overload, but what there was in fact
was a non-information overload.
Richard Saul Wurman, What-If, Could-Be (Philadelphia, 1976)


## стр. 86

Data-Ink and Graphical Redesign
Data graphics should draw the viewer's attention to the sense and
substance of the data, not to something else. The data graphical
form should present the quantitative contents. Occasionally artful-
ness of design makes a graphic worthy of the Museum of Modern
Art, but essentially statistical graphics are instruments to help
people reason about quantitative information.
Playfair's very first charts devoted too much of their ink to
graphical apparatus, with elaborate grid lines and detailed labels. This
time-series, engraved in August 178s, is from the early pages of
The Commercial and Political Atlas:
CHART of IMPORTS and EXPORTS gf ENGLAND to and from all NoRTHAMERICA
From the Year 1790 to 1y82 by W Playfair
Milians
100:000
Milhons
BALLANCE FAVOUR OFLNOLAND
100:000
Nlions
Fine
Amerilca
199:000
Hilhon
BALLANCE M HAVOUR O LNGLAN
Lineof
invorts
1280
12170
17181
000
The Botton Line s diwided inlo Tears the right-hand Line into HUINDRED THoUsAND PoUNDs
AinstieSautpe
Publjhdasthe.ctairecus eostdugLy85.


## стр. 87

92
THEORYOFDATAGRAPHICS
Within a year Playfair had eliminated much of the non-data
detail in favor of cleaner design that focused attention on the
time-series itself. He then began working with a new engraver
and was soon producing clear and elegant displays:
1190
180
170
160
150
140
BALANCE n
180
FAVOUR f
120
ENGLAND,
110
90
80
70
60
50
40
80
20
10
1760
1770
1730
1740
1720
1710
1780
1700
The Bottom line is divided tnto ears, the Right hand line into Llo0 each.
ublishadae che AetdirengverMay 786,by Wr'Playtair
NeelewaulpfS52,Srand,Londom.
This improvement in graphical design illustrates the fundamental
principle of good statistical graphics:
Above all else show the data.
The principle is the basis for a theory of data graphics.


## стр. 88

DATA-INK
93
Data-Ink
A large share of ink on a graphic should present data-information,
the ink changing as the data change. Data-ink is the non-erasable
core of a graphic, the non-redundant ink arranged in response
to variation in the numbers represented. Then,
data-ink
Data-ink ratio
total ink used to print the graphic
= proportion of a graphic's ink devoted to the
non-redundant display of data-information
= 1.o - proportion of a graphic that can be erased
without loss of data-information.
A few graphics use every drop of their ink to convey measured
quantities. Nothing can be erased without losing information in
these continuous eight tracks of an electroencephalogram. The data
change from background activity to a series of polyspike bursts.
Note the scale in the bottom block, lower right:
LE-LM
RF-RM
LM-LO
RM-RO
RT-RO
Kenneth A.Kooi, Fundamentals of Elec-
troencephalography (New York, 1971),
P. 110.


## стр. 89

94
THEORYOFDATAGRAPHICS
Most of the ink in this graphic is data-ink (the dots and labels
on the diagonal), with perhaps 10-2o percent non-data-ink
(the grid ticks and the frame):
100M
Sequoia
Fir
Whale
Kelp
• Birch
10M
Balsam
Dog-wood.
Rhino
Elephant
Deer
IM
".Snake
Man
Fox.
Beaver
Lemming
Crab
10cm
oNewt
Turtle
Scallop:Frog
Snail'.Chamelcon
Bee
Oyster
John Tyler Bonner, Size and Cycle:An
1cm
Horse Fly
Essay on the Structure of Biology (Prince-
House Fly
.Clam
ton, 196s), p. 17.
Daphnia
Drosophila
1mm
Stentor
Paramecium
The length of an organism at the time of reproduc-
tion in relation to the generation time, plotted on a logarithmic
100m
•Didinium
Tetrahymena
scale.
, Euglena
.Spirochaeta
10m
E. Coli
,Pseudomonas
'B. Aureus
1μ
I hour
1 day1weekImonth 1year
10 ycars
100 years
GENERATIONTIME
In this display with nearly all its ink devoted to matters other
than data, the grid sea overwhelms the numbers (the faint points
scattered about the diagonal):
Relationsbip of Actusl Rates of Registration to Predicted Rates
(104 citien1960).
ACTUAL


## стр. 90

DATA-INK
95
Another published version of the same data drove the share of
data-ink up to about o.7, an improvement:
100
06
80
PREDICTED
70
60
50
40
45°
30
50
60
80
90
40
70
100
ACTUAL
Relationship of Actual Rates of Registration to Predicted Rates (104 cities 1960).
But a third reprint publication of the same figure forgot to plot
the points and simply retraced the grid lines from the original,
including the excess strip of grid along the top and right margins.
The resulting figure achieves a graphical absolute zero, a null data-
ink ratio:
Figure 19.1Relationship of Actual Rates of Registration to Predicted Rates
(104 cities, 1960)
100.0
95.0
90.0
Predicted
The three graphics were published in,
respectively,StanleyKelley,Jr.,Richard
65.0
E. Ayres, and William G. Bowen, “Reg-
60.0
istration and Voting: Putting First
55.0
Things First,American Political Science
50.0
Review, 61 (1967), 371; then reprinted
in Edward R. Tufte, ed., The Quantita-
tive Analysis of Social Problems (Reading,
Mass., 1970), p. 267; and reprinted
again in William J. Crotty, ed., Public
Opinion and Politics: A Reader (New
50.0
65.0
90.0
York, 1970), p.364.
Actual


## стр. 91

96
THEORYOFDATAGRAPHICS
Maximizing the Share of Data-ink
. The larger the share of a graphic's ink devoted to data, the better
(other relevant matters being equal):
Maximize the data-ink ratio, within reason.
Every bit of ink on a graphic requires a reason. And nearly always
that reason should be that the ink presents new information.
The principle has a great many consequences for graphical editing
and design. The principle makes good sense and generates reason-
able graphical advice--for perhaps two-thirds of all statistical
graphics. For the others, the ratio is ill-defined or is just not appro-
priate. Most important, however, is that other principles bearing on
graphical design follow from the idea of maximizing the share of
data-ink.
Two Erasing Principles
The other side of increasing the proportion of data-ink is an
erasing principle:
Erase non-data-ink, within reason.
Ink that fails to depict statistical information does not have much
interest to the viewer of a graphic; in fact, sometimes such non-
data-ink clutters up the data, as in the case of a thick mesh of grid
lines. While it is true that this boring ink sometimes helps set the
stage for the data action, it is surprising, as we shall see in Chapter
7, how often the data themselves can serve as their own stage.
Redundant data-ink depicts the same number over and over. The
labeled, shaded bar of the bar chart, for example,
35.9
unambiguously locates the altitude in six separate ways (any five
of the six can be erased and the sixth will still indicate the height):
as the (1) height of the left line, (2) height of shading, (3) height
of right line, (4) position of top horizontal line, (s) position (not
content) of number at bar's top, and (6) the number itself. That is


## стр. 92

DATA-INK
97
more ways than are needed. Gratuitous decoration and reinforce-
ment of the data measures generate much redundant data-ink:
120
100-
80
60
40-
20 
1939-40
1943-44
1947-48
1951-52
1955-56
1959-60
1963-64
1967-68
1971-72
1975-76
Bilateral symmetry of data measures also creates redundancy,
as in the box plot, the open bar, and Chernoff faces:
Half-faces carry the same information as full faces. Halves may
be easier to sort (by matching the right half of an unsorted face
to the left half of a sorted face) than full faces. Or else an
asymmetrical full face can be used to report additional variables.1
Bilateral symmetry doubles the space consumed by the design
in a graphic, without adding new information. The few studies
1BernhardFlury and HansRiedwyl,
"Graphical Representation of Multi-
done on the perception of symmetrical designs indicate that “"when
variate Data by Means of Asymmetrical
looking at a vase, for instance, a subject would examine one of its
Faces,Journal of the American Statistical
Association, 76 (December 1981), 757-
symmetric halves, glance at the other half and, seeing that it was
765.
identical, cease his explorations. . . . The enjoyment of symmetry
: . lies not with the physical properties of the figure. At least eye
2Leonard Zusne,Visual Perception of
movements suggest anything but symmetry, balance, or rest."2
Form (New York, 1970), pp. 256-257.


## стр. 93

98
THEORYOFDATAGRAPHICS
Redundancy, upon occasion, has its uses: giving a context and
order to complexity, facilitating comparisons over various parts of
the data, perhaps creating an aesthetic balance. In cyclical time-
series, for example, parts of the cycle should be repeated so that
the eye can track any part of the cycle without having to jump
back to the beginning. Such redundancy possibly improves Marey's
188o train schedule. Those people leaving Paris or Lyon in the
evening find that their trains run off the right-hand edge of the
chart, to be picked up on the left again:
MONTEREA
TONNERRE
Muithon
Lwan
Chagry
MACON
LYONP
Attaching an extra half cycle makes every train in the first 24
hours of the schedule a continuous line (as would mounting the
original on a cylinder):
PAR1S..
MONTEREA
LarecAs
TONNERRE
Larlmme
Chagny
MACON


## стр. 94

DATA-INK
99
And, similarly, instead of once around the world in this display
Kirk Bryan and Michael D. Cox,"The
of surface ocean currents, one and two-thirds times around is better:
Circulationof theWorldOcean:A
Numerical Study. Part 1, A Homoge-
neous Model,"Journal of Physical Ocean-
ography,2 (1972),330.
30°
30
60
Loc


## стр. 95

1OO THEORY OFDATA GRAPHICS
Most data representations, however, are of a single, uncomplicated
number, and little graphical repetition is needed. Unless redundancy
has a distinctly worthy purpose, the second erasing principle applies:
Erase redundant data-ink, within reason.
Application of the Principles in Editing and Redesign
Just as a good editor of prose ruthlessly prunes out unnecessary words,
so a designer of statistical graphics should prune out ink that fails
to present fresh data-information. Although nothing can replace
a good graphical idea applied to an interesting set of numbers,
editing and revision are as essential to sound graphical design work
as they are to writing. T. S. Eliot emphasized the “capital impor-
tance of criticism in the work of creation itself. Probably, indeed,
the larger part of the labour of an author in composing his work
is critical labour; the labour of sifting, combining, constructing,
expunging, correcting, testing: this frightful toil is as much critical
3T. S. Eliot, "The Function of Criti-
as creative."3
cism," in Selected Essays 1917-1932
Consider this display, which compares each long bar with the
(New York, 1932), p. 18.
adjacent short bar to show the viewer that, under'the various
experimental conditions, the long bar is longer:
12
10-
10
40
30
20
10
James T. Kuznicki and N. Bruce Mc-
Cutcheon,"Cross-Enhancement of the
Sour Taste on Single Human Taste
post GS
Papillae," Journal of Experimental Psy
pro Gs
pro tea
post to
chology: General, 108 (1979), 76.


## стр. 96

DATA-INK
101
Vigorous pruning improves the graphic immensely, while still
retaining all the data of the original. It is remarkable that erasing
alone can work such a transformation:
40-
30 -
20-
10 -
The horizontals indicate the paired comparisons and would change
if the experimental design changed-so they count as information-
carrying. All the asterisks are out since every paired comparison
was statistically significant, a point that the caption can note. Here
is the mix of non-data-ink and redundant data-ink that was erased,
about 6s percent of the original:
10


## стр. 97

102
THEORYOFDATAGRAPHICS
The data graphical arithmetic looks like this-the original design
equals the erased part plus the good part:
20-
post Os
pro too
post too
The next graphic, drawn by the distinguished science illustrator
Roger Hayward, shows the periodicity of properties of chemical
elements, exemplified by atomic volume as a function of atomic
number. The data-ink ratio is less than o.6, lowered because the
76 data points and the reference curves are obscured by the 63 dark
grid marks arrayed over the data plane like a precision marching
band of 63 mosquitoes:
60
Volume
Atomic
20
10
20
40
50
60
70
80
90
30
Linus Pauling, General Chemistry (San
Atomic
Number
Francisco,1947),P.64.


## стр. 98

DATA-INK 103
The grid ticks compete with the essential information of the graphic,
the curves tracing out the periods and the empirical observations.
The little grid marks and part of the frame can be safely erased,
removed from the denominator of the data-ink ratio:
50
70
30
10
06
The uncluttered display brings out another aspect of the data:
several of the elements do not fit the smooth theoretical curves
all that well. The data-ink ratio has increased to about .9, with
only the frame lines remaining as pure non-information:
Volume
40
Atomic
40
20
60
80
Atomic Number


## стр. 99

104
THEORYOFDATAGRAPHICS
The reference curves prove essential for organizing the data to
show the periodicity. The curves create a structure, giving an
ordering, a hierarchy, to the fow of information from the page:
Volume
Atomic
20
40
50
70
60
20
30
80
10
90
Atomic)
Number
Restoring the grid fails to organize the data. The ticks are too
powerful, and they also add a disconcerting visual vibration to the
graphic. With the ticks, the reference curves become all the more
necessary, since the eye needs some guidance through the maze of
dots and crosses:
Voiume
Atomic
20
10
20
30
40
50
60
70
80
06
AtomicNumber


## стр. 100

DATA-INK 105
The space opened up by erasing can be effectively used. Labels for
the initial elements of each period, an alkali, show the beginning
of each cycle in the periodic table of elements—and in the graphic.
The unusual rare-earths are indicated. In addition, the label and
numbers on the vertical axis are turned to read from left to.right
rather than bottom to top, making the graphic slightly more
accessible, a little more friendly:
55
60
Rb
37
Fr:
871
:K
j19
40
Atomic
Volume
20
the rare
13
earths
20
40
60
80
AtomicNumber
Conclusion
Five principles in the theory of data graphics produce substantial
and yield a series of design options through cycles of graphical
revision and editing.
Above all else show the data.
Maximize the data-ink ratio.
Erase non-data-ink.
Erase redundant data-ink.
Revise and edit.


## стр. 101

With savage pictures fill their gaps
And o'er unhabitable downs
Place elephants for want of towns.
Jonathan Swift's indictment of 17th-century cartographers


## стр. 102

Chartjunk: Vibrations, Grids, and Ducks
The interior decoration of graphics generates a lot of ink that does
not tell the viewer anything new. The purpose of decoration varies
-to make the graphic appear more scientific and precise, to enliven
the display, to give the designer an opportunity to exercise artistic
skills. Regardless of its cause, it is all non-data-ink or redundant
data-ink, and it is often chartjunk. Graphical decoration, which
prospers in technical publications as well as in commercial and
media graphics, comes cheaper than the hard work required to
produce intriguing numbers and secure evidence.
Sometimes the decoration is thought to refect the artist's fun-
damental design contribution, capturing the essential spirit of the
data and so on. Thus principles of artistic integrity and creativity
are invoked to defend-even to advance-the cause of chartjunk.
There are better ways to portray spirits and essences than to get
them all tangled up with statistical graphics.
Fortunately most chartjunk does not involve artistic considera-
tions. It is simply conventional graphical paraphernalia routinely
added to every display that passes by: over-busy grid lines and
excess ticks, redundant representations of the simplest data, the
debris of computer plotting, and many of the devices generating
design variation.
Like weeds, many varieties of chartjunk flourish. Here three
widespread types found in scientific and technical research
work are catalogued-unintentional optical art, the dreaded grid,
and the self-promoting graphical duck. A hundred chartjunky
examples from commercial and media graphics have been forgone
so as to demonstrate the relevance of the critique to the profes-
sional scientific production of data graphics.
Unintentional Optical Art
Contemporary optical art relies on moire effects, in which the
design interacts with the physiological tremor of the eye to pro-
duce the distracting appearance of vibration and movement.


## стр. 103

108
THEORYOFDATAGRAPHICS
The effect extends beyond the ink of the design to the whole page.
When exploited by the experts, such as Bridget Riley and Victor
Vasarely, op art effects are undoubtedly eye-catching.
But statistical graphics are also often drawn up so as to shimmer.
This moire vibration, probably the most common form of graph-
ical clutter, is inevitably bad art and bad data graphics. The noise
clouds the fow of information as these examples from technical and
Instituto deExpansaoCommercial,
Brasil: Graphicos Economicos-Estatisticas
scientific publications illustrate:
(Rio de Janeiro, 1929), p. 15
TECIDOS DE ALGODAO
5690
(COTONNADES)
(COTTON TEXTILES)
(PROOUCTION)PROOUCCAO(PRODUCTION)
0225
(EUSEAUX)FUZOS (SHUTTLS)
(METERS) TEARES ILOOMS)
PTION
RIO
FABRICASDETECIDOS
PRODUCCAODETECIDOS
DE JANEIRO
ALAGCAS
(FABRIQUES DETISSUS)
(PRODUCTIONOTTISSUS) ETEXTILE PRODUCTION)
IRASH
FACTORIES
( COTTON
METROS
600 903.000
679.571.000
695.c63 000]
[020]
[257]
ESANIO
0929
1984
6926
0360
192
1937
YARAN
138752
COnTO3 Ot RC13
[41592]
CAPIAES DAS FABRICAS
CONTOS DE REIS
(FACTORYCAPITAE)
IMPOSTOSDECONSUMOTECIDOS
4026
IMPORTATION)
IMPORTACAO
KEOSRAMMAS
1925]
LFOL


## стр. 104

CHARTJUNK 109
2.0
2.0
Severity of Aortic Regurgitation
1.5
1.5
1.0
1.0
0.5
0.0
0.0
1-6
7-12
13-18
19-24
25-30
31-36
37-42
43-48
Months after Operation
Figure 2. Serial Echocardiographic Assessments of the Severity of Regurgitation in the Pulmonary Autograft in 31 Patients.
moderate; and 3.0, severe.
On this page, what should have been simple tables are turned into
Nicholas T. Kouchoukos, et al.,
bad graphics published in major scientific journals. Above a duck
"Replacement of the Aortic Root with
a Pulmonary Autograft in Children and
moiré with an unintentional Necker Illusion, as the two back planes
Young Adults with Aortic-Valve Disease,
optically flip to the front. Some pyramids conceal others; and one
The New England Journal of Medicine, 330
(January 6, 1994), p. 4.
variable (stacked depth of the stupid pyramids) has no label or scale.
Below, we learn very little about data, but do discover that moire
vibration may well be at a maximum for equally spaced bars:
70
(10)
10
mansoni
50
James T. Kuznicki and N. Bruce Mc-
Cutcheon,"Cross-Enhancementof the
SourTasteonSingleHumanTaste
30
[1*c]glucose.
Papillae,Journal of Experimental Psy
10
chology: General, 108 (1979), 76.
Eain M. Cornford and Marie E.Huot,
10
"GlucoseTransferfromMaletoFemale
Schistosomes," Science, 213 (September
0.5
11, 1981), 1270.


## стр. 105

110
THEORYOFDATAGRAPHICS
And, finally, from the style sheet once provided by the Journal
of the American Statistical Association, a graphic described as
'an example of a figure prepared in the proper form:
A. Average Probabilities of W from N(1,1)
withn=10
AVERAGE
PROBABILITY
0.15
“JASA Style Sheet,Journal of the Amer-
Foro
ican Statistical Association,71(March
1976), 260-261.
15
its simple information. The vibrating lines are poorly drawn,
unevenly spaced, and misaligned with the vertical axis.
Vibrating chartjunk even frequents the graphics of major
scientific journals:
The ten most frequently cited
Percentage of
Number of
(footnoted) scientific journals: random
graphics with
graphics
sample of issues published 1980-1982
moire vibration
in sample
Biochemistry
2%
568
Journal of Biological Chemistry
2%
565
Journal of the American Chemical Society
3%
317
6%
Journal of Chemical Physics
327
Biochimica et Biophysica Acta
8%
432
11%
Nature
225
Proceedings of the National Academy of
12%
438
Sciences, U.S.A.
Lancet
15%
364
17%
Science
311
21%
New England Journal of Medicine
338


## стр. 106

CHARTJUNK111
Moire effects have proliferated with computer graphics (in
programs such as Excel). Such unfortunate patterns were once
generated by means of thin plastic transfer sheets; now the
computer produces instant chartjunk. Shown here are a few of
the many vibrating possibilities. Cross-hatching should be replaced
with tint screens of shades of gray. Specific areas on a graphic
should be labeled with words rather than encoded with hatching.
This form of chartjunk is a twentieth-century innovation, and
computer graphics are multiplying it more than ever. The handbooks
and textbooks of statistical graphics, along with user's manuals
for computer graphics programs, are filled up with vibrating
graphics, presented as exemplars of design. Note the high


## стр. 107

112
THEORY OF DATA GRAPHICS
proportion of chartjunky graphics in the more recent publications.
Computer graphics are particularly active:
Textbooks and handbooks of statistical graphics;
Percentage of
and manuals for computer graphics programs
graphics with
Total number
(ordered by date of publication)
moire vibration
of graphics
12%
Willard C. Brinton, Graphic Methods for
255
Presenting Facts (New York, 1914)
29%
R. Satet, Les Graphiques (Paris, 1932)
28
Herbert Arkin and Raymond R. Colton, Graphs:
17%
95
How to Make and Use Theni (New York, 1936)
46%
Mary Eleanor Spear, Charting Statistics
134
(New York, 1952)
32%
Anna C. Rogers, Graphic Charts Handbook
201
(Washington, D.C., 1961)
14%
F. J. Monkhouse and H. R. Wilkinson, Maps
322
and Diagrams (London, third edition, 1971)
22%
Calvin F. Schniid and Stanton E. Schmid,
399
Handbook of Graphic Presentation (New York,
second edition, 1979)
34%
A. J. MacGregor, Graphics Simplified
65
(Toronto, 1979)
68%
The user's nmanual for a widely distributed
28
computer graphics package: SAS/GRAPH User's
Guide (Cary, North Carolina, 1980)
The manual for a very extensive computer
53%
459
graphics program: Tell-A-Graf User's Manual
(San Diego, 1981)
Can optical art effects ever produce a better graphic? Bertin
exhorts: “It is the designer's duty to make the most of this variation;
to obtain the resonance [of moiré vibration] without provoking
an uncomfortable sensation: to firt with ambiguity without
succumbing to it."1 But can statistical graphics successfully
1 Jacques Bertin, Semiology of Graphics:
"firt with ambiguity"? It is a clever idea, but no good examples
Diagrams, Networks, Maps (Madison,
Wisconsin, 1983, translated by William J.
are to be found. The key difficulty remains: moire vibration
Berg), p. 8o; this book is the English
is an undisciplined ambiguity, with an illusive, eye-straining quality
translation of Bertin's important work,
that contaminates the entire graphic. It has no place in data
Semiologie graphique (Paris, 1967).
graphical design.
The Grid
One of the more sedate graphical elements, the grid should usually
be muted or completely suppressed so that its presence is only
implicit-lest it compete with the data. Grids are mostly for the
initial plotting of data at home or office rather than for putting


## стр. 108

CHARTJUNK 113
into print. Dark grid lines are chartjunk. They carry no informa-
tion, clutter up the graphic, and generate graphic activity unrelated
to data information. This grid camouflages the profile of the data in
the age-sex pyramid of the population of France in 1967:
Population of France,by Age and Sex: January 1,1967
AGE
YEAROFBIRTH
YEAROFBIRTH
1866
1866
(a) Military losses in World War!
(b) Deficit of births during World War I
96
FEMALES
MALES
(c) Mititary losses in World War Il
90
1876
(d) Deficit of births during World War Il
1876
(e) Rise of births due to demobilization ater World War ll
85
1886
80
1886
75
1896
70
1896
1906
60
1906
1916
50
1916
45
1926
1926
35
1936
30
1936
25
1946
20
1946
15
1956
1956
1966
J1966
500
400
300
200
100
200
300
400
100
500
POPULATIONINTHOUSANOS
A revision quiets the grid and gives emphasis to the data:
Based on data inInstitutNational dela
Statistique et des Etudes Economiques,
Annuaire statistique de la France, 1968
(Paris, 1968), Pp. 32-33; redrawn in
Henry S. Shryock and Jacob S. Siegel,
The Methods and Materials of Demography
(Washington,D.C.,1973),vol.1,242.


## стр. 109

114
THEORY OF DATA GRAPHICS
The space occupied by the doubled grid lines consumes 18 per-
Paul A. Tukey and John W. Tukey,
cent of the area of this otherwise most ingenious design, a “multi-
"Data-Driven View Selection; Agglom-
eration and Sharpening," in Vic Barnett,
window plot."' Optical white dots appear at the intersections of
ed., Interpreting Multivariate Data (Chi-
the grid lines. (The plot shows the following: The large square
chester, England, 1981), 231-232.
contains X,, X, scatterplots for the indicated levels of X, and Xs.
The marginal plots on the right are conditioned on Xg and the
plots at the top on X. The upper right corner shows the uncon-
ditional Xy, X, scatter.) Redrawing eliminates the vibration:
PLOT
ULTIWINDOW
OF
PARTICLE
PHYSICS
MOMENTUM
DATA
601
601
3.2
2.7
2.2
1.7
1.2
0.7
0.2
601
-0.4
0.6
1.2
2.4
1.8
3.0
log ×1


## стр. 110

CHARTJUNK
115
The grid in the classic Marey train schedule is very active:
10
MIDI
10
PARIS.
DNIW
Moret
MONTEREAU
Laroche
TONNERRE
Ler laumes
DIJON
Chagry
Chalonrv-Cine
MACON
mtdor
LYON Perache
IQ1W
10
MINUIT
(512.)
Thinning the grid lines helps a little bit:
MID1
10
MINUIT
PARIS..
 PARIS.
Moret
Moret
MONTEREAU
MONTEREAU
Larocha
Larocha
TONNERRE
TONNERRE
NuitsKaois
Muitsv-Raoir
Larlaumes
Lulaumes
DIJON
DIJON
Chagry
Chagry
Chalon-Cin
MACON
MACON
$Cern
Stemaivat
LYONPerracbe
LYONPerracbe
10
MINUIT
MIDI
(312x.)


## стр. 111

116
THEORYOFDATAGRAPHICS
A better treatment, however, is a gray grid:
MID1
PAR
PARIS
Moret
MONTEREAU
Moret
MONTEREAU
Laroche
TONNERRE
TONNERRE
Nuitsv-aoii
Lwlaumes
LerLavrer
DIJON
DIJON
Chagry
Chagry
Chalonrv-Cins
Chalonv-oine
MACON
MACON
S.Ce
LYONPe
10
MINUIT
MIDI
(51210.)
(512K.)
When a graphic serves as a look-up table, then a grid may help
in reading and interpolating. But even in this case the grids should
be muted relative to the data. A gray grid works well and, with a
delicate line, may promote more accurate data reconstruction
than a dark grid.
Most ready-made graph paper comes with a darkly printed grid.
The reverse (unprinted) side should be used, for then the lines
show through faintly and do not clutter the data. If the paper is
heavily gridded on both sides, throw it out.
Self-Promoting Graphics: The Duck
When a graphic is taken over by decorative forms or computer
debris, when the data measures and structures become Design
Elements, when the overall design purveys Graphical Style rather
than quantitative information, then that graphic may be called a
duck in honor of the duck-form store, “"Big Duck." For this building
the whole structure is itself decoration, just as in the duck data
graphic. In Learning from Las Vegas, Robert Venturi, Denise Scott


## стр. 112

CHARTJUNK 117
Brown, and Steven Izenour write about the ducks of modern
architecture-and their thoughts are relevant to the design of data
graphics as well:
When Modern architects righteously abandoned ornament on
buildings, they unconsciously designed buildings that were
ornament. In promoting Space and Articulation over sym-
bolism and ornament, they distorted the whole building into
a duck. They substituted for the innocent and inexpensive
2Robert Venturi, Denise Scott Brown,
practice of applied decoration on a conventional shed the
and Steven Izenour, Learning from Las
rather cynical and expensive distortion of program and struc-
Vegas (Cambridge, revised edition,
ture to promote a duck. . . . It is now time to reevaluate the
1977),p.163.The initial statement of
once-horrifying statement of John Ruskin that architecture is
the duck concept isfound on pp.87-103.
the decoration of construction, but we should append the
warning of Pugin: It is all right to decorate construction but
Big Duck, Flanders, New York; photo-
never construct decoration.2
graph by Edward Tufte, July 2000.


## стр. 113

118
THEORYOFDATAGRAPHICS
The addition of a fake perspective to the data structure clutters
many graphics. This variety of chartjunk, now at high fashion in
the world of Boutique Data Graphics, abounds in corporate annual
reports, the phony statistical studies presented in advertisements,
the mass media, and the more muddled sorts of social science
research.
A series of weird three-dimensional displays appearing in the
magazine American Education in the 197os delighted connoisseurs
of the graphically preposterous. Here five colors report, almost by
happenstance, only five pieces of data (since the division within
each year adds to 1oo percent). This may well be the worst graphic
ever to find its way into print:
Percent of
AGE STRUCTUREOF COLLEGEENROLLMENT
total enrollment
72.0
72-
71 -
70.8
70 -
69-
68-
67.2
67
67.0
66.4
66-
UNDER25
34
25ANDOVER
33.6
33-
328
32-
31-
30-
29—
292
28-
280
1972
1973
1974
1975
1976


## стр. 114

CHARTJUNK
119
There are some superbly produced ducks:
William L. Kahrl, et al., The California
Water Atlas (Sacramento, 1978, 1979),
p. 55.
Applied Irrigation Water
NorthCoastal
1972
North
Lahontan
Crop Types
MiscellaneousField
Pasture
Miscellaneous Truck
MeadowPasture
Rice
Sugar Beets
420.000
Cotton
Alfalfa
Tomatoos
DeciduousOrchard
Grapes
SubtropicalOrchard
Eachblockropresents5.000acre-leetofwaterappliedtothatcroptype
707,000
6,017,000
Numberrepresentsthetoualacre-fcetofappliedwaterinthatHydrologicBasinarea
Delta-C
2,474,000
.466000
SouthLahontan
1,025,00
306:000
Colorado Desert
SouthCoastal
922.000
3,217,000


## стр. 115

120
THEORYOFDATAGRAPHICS
Occasionally designers seem to seek credit merely for possessing
a new technology, rather than using it to make better designs.
Computers and their affiliated apparatus can do powerful things
for good data analysis. But at least a few computer graphics only
evoke the response "Isn't it remarkable that the computer can be
programmed to draw like that?" instead of “My, what interesting
data."
60
INFLATION (N=UIS)
ARTicles
UNEMPLOYMENT (N=1OO)
SHORTAGES
(N=68)
35
RACE
PERCENT CRITICAL
(N=103)
CRIHE
(N=123)
25
GOVT. POHER (N=1SE)
20
CONFIDENCE (N=268)
15
HATERGATE (N-S37)
10
COnPETeNCE (N=322)
In
SHORT
CRIME
ConF
Unek
RACE
GOVTPOH
MATERG
ISSUE AREaS
The symptoms of the We-Used-A-Computer-To-Build-A-Duck
Arthur H. Miller, Edie N. Goldenberg,
Syndrome appear in this display from a professional journal: the
and Lutz Erbring,“Type-Set Politics:
ImpactofNewspapersonPublicCon-
thin substance; the clotted, crinkly lettering all in upper-case sans
fidence,American Political Science
serif; the pointlessly ordered cross-hatching; the labels written
Review, 73 (1979), 67-84.
in computer abbreviations; the optical vibration-all these the
by-products of the technology of graphic fabrication. The overly
busy vertical scaling shows more percentage markers and labels
than there are actual data points. The observed values of the
percentages should be printed instead. Since the information con-
sists of a few numbers and a good many words, it is best to pass
up the computerized graphics capability this time and tell the
story with a table:


## стр. 116

CHARTJUNK
121
Content and tone of front-page
Percent of articles with
articles in 94 U.S. newspapers,
Number
negative criticism of
of articles
OctoberandNovember,1974
specific person or policy
Watergate: defendants and prosecutors,
537
49%
Ford's pardon of Nixon
Infation, high cost of living
415
28%
322
Government competence: costs, quality,
30%
salaries of public employees
266
Confidence in government: power of
52%
special interests, trust in political
leaders, dishonesty in politics
154
Government power: regulation of business,
42%
secrecy, control of CIA and FBI
Crime
123
30%
Race
103
25%
Unemployment
100
13%
Shortages: energy, food
68
16%
Conclusion
Chartjunk does not achieve the goals of its propagators. The
overwhelming fact of data graphics is that they stand or fall on
their content, gracefully displayed. Graphics do not become
attractive and interesting through the addition of ornamental
hatching and false perspective to a few bars. Chartjunk can turn
bores into disasters, but it can never rescue a thin data set. The
best designs (for example, Minard on Napoleon in Russia, Marey's
graphical train schedule, the cancer maps, the Times weather his-
tory of New York City, the chronicle of the annual adventures
of the Japanese beetle, the new view of the galaxies) are intriguing
and curiosity-provoking, drawing the viewer into the wonder of the
data, sometimes by narrative power, sometimes by immense detail,
and sometimes by elegant presentation of simple but interesting
data. But no information, no sense of discovery, no wonder, no
substance is generated by chartjunk.
Forgo chartjunk, including
moire vibration,
the grid, and the duck.


## стр. 117

Painting is special, separate, a matter of meditation and contemplation,
for me, no physical action or social sport. As much consciousness as
possible. Clarity, completeness, quintessence, quiet. No noise, no schmutz,
no schmerz, no fauve schwarmerei. Perfection, passiveness, consonance,
consummateness. No palpitations, no gesticulation, no grotesquerie.
Spirituality, serenity, absoluteness, coherence. No automatism,
no accident, no anxiety, no catharsis, no chance. Detachment,
disinterestedness, thoughtfulness, transcendence. No humbugging,
no button-holing, no exploitation, no mixing things up.
Ad Reinhardt, statement for the catalogue of the exhibition, “"The New Decade:
3s American Painters and Sculptors," Whitney Museum of American Art,
New York, 1955.


## стр. 118

Data-Ink Maximization and Graphical Design
So far the principles of maximizing data-ink and erasing have
helped to generate a series of choices in the process of graphical
revision. This is an important result, but can the ideas reach be-
yond the details and particularities of editing? Is it possible to do
what a theory of graphics is supposed to do, that is, to derive new
graphical forms? In this chapter the principles are applied to many
graphical designs, basic and advanced, including box plots, bar
charts, histograms, and scatterplots. New designs result.
Redesign of the Box Plot
Mary Eleanor Spear's “"range bar"
Range from towest to highest amount
Median
k Interauartile Range+
maximum
and John Tukey's “"box plot"
quartile
median
quartile
MaryEleanorSpear, Charting Statistics
(New York, 1952), p. 166; and John W.
Tukey, Exploratory Data Analysis (Reading,
minimum
Massachusetts, 1977).


## стр. 119

124
THEORYOFDATA GRAPHICS
can be mostly erased without loss of information:
The revised design, a quartile plot, shows the same five numbers. It
is easy to draw by hand or computer and, most importantly, can
replace the conventional scatterplot frame. The straightedge need
only be placed on the paper once to draw the quartile plot, com-
pared to six separate placings for the box plot. An alternative is
but this design will not work effectively to frame a scatterplot.
Nor does it look very good.
Perhaps special emphasis should be given to the middle half of
the distribution, however, as in the box plot. This can be done by
changing line weights
or, even better, by offsetting the middle half:
This latter design is the preferred form of the quartile plot. It uses
the ink effectively and looks good.
In these revisions of the box plot, the principle of maximizing
data-ink has suggested a variety of designs, but the choice of the
best overall arrangement naturally also rests on statistical and
aesthetic criteria--in other words, the procedure is one of reasonable
data-ink maximizing.


## стр. 120

DATA-INK MAXIMIZATION 12S
The same logic applies to many similar designs, such as this
'parallel schematic plot." The original required 8o separate plac-
ings of the straightedge, so horizontals and 3o verticals:
An erased version requires only 1o verticals to show the same
information:
The large reduction in the amount of drawing is relevant for the
use of such designs in informal, exploratory data analysis, where
the research worker's time should be devoted to matters other
than drawing lines.


## стр. 121

126
THEORYOFDATAGRAPHICS
Redesign of the Bar Chart/Histogram
Here is the standard model bar chart, with the design endorsed by
the practices and the style sheets of many statistical and scientific
publications:
Its architecture differs little from Playfair's original design:
Exports and Imports of SOTLAND to and from ifferent parts for one Yer from ('hriftmuas 178o to Chritmas 781
150
260
280
60
80
200
06
L30n,o00
MmesefPlace
Jerrey &e.
hreland.
oland
Grenland
Pufra
Brtugal
Holand
Jweden.
Gusrley
Cermay
Deumarkand
Noray
Flunders
We Indes
-Amerrea.
Ruoa
hreland.
The lpright divjions are Ten Thouand Pounds each. The Black Lines are Eyports the Ribbel lines Imperts
LabbihedurtheArtdieraeneysebeWmPlprhin


## стр. 122

DATA-INK MAXIMIZATION 127
The box can be erased:
And the vertical axis, except for the ticks:
Even part of the data measures can be erased, making a white
grid, which shows the coordinate lines more precisely than ticks
alone:
15%
10%
5%


## стр. 123

128
THEORYOFDATAGRAPHICS
The white grid eliminates the tick marks, since the numerical labels
on the vertical are tied directly to the white lines:
15%
10%
5%
Although the intersection of the thicker bar with the thinner base-
line creates an attractive visual effect (but also the optical illusion
of gray dots at the intersections), the baseline can be erased since
the bars define the end-point at the bottom:
Still, a thin baseline looks good:


## стр. 124

DATA-INKMAXIMIZATION
129
Erasing and data-ink maximizing have induced changes in the
plain old bar chart. The techniques-no frame, no vertical axis,
no ticks, and the white grid-apply to other designs:
Variable Width Notched Box Plot
Robert McGill, John W. Tukey, and
109
Wayne A. Larsen,"Variations of Box
Plots,American Statistician, 32 (1978),
12-16.
Telephone
s,ruow
underTTto23to56ToToTTto15
Years Lived in Chicago
TelephoneBill.ysYears.Lived inChicago
Significant Differenceat Rough 95% Leve!
Non-overlappingofNotches,Indicate
NoTE -Y Axis Scale is Logarithmic
80
40
20
10


## стр. 125

130
THEORYOFDATA GRAPHICS
Redesign of the Scatterplot
Consider the standard bivariate scatterplot:
A useful fact, brought to notice by the maximization and erasing
principles, is that the frame of a graphic can become an effective
data-communicating element simply by erasing part of it. The
frame lines should extend only to the measured limits of the data
rather than, as is customary, to some arbitrary point like the next
round number marking off the grid and grid ticks of the plot.
That part of the frame exceeding the limits of the observed data
is trimmed off:
The result, a range-frame, explicitly shows the maximum and min-
imum of both variables plotted (along with the range), information
available only by extrapolation and visual estimation in the con-
ventional design. The data-ink ratio has increased: some non-data-
ink has been erased, and the remainder of the frame, now carrying
information, has gone over to the side of data-ink.


## стр. 126

DATA-INK MAXIMIZATION 131
max
min Y;
min Xi
Ix xeu
Nothing but the tails of the frame need change:
Conventional Scatterplot
Range-Frame
A range-frame does not require any viewing or decoding in-
structions; it is not a graphical puzzle and most viewers can easily
tell what is going on. Since it is more informative about the data
in a clear and precise manner, the range-frame should replace the
non-data-bearing frame in many graphical applications.


## стр. 127

132
THEORYOFDATAGRAPHICS
A small shift in the remaining ink turns each range-frame into
a quartile plot:
Erasing and editing has led to the display of ten extra numbers
(the minimum, maximum, two quartiles, and the median for both
variables). The design is useful for analytical and exploratory data
analysis, as well as for published graphics where summary char-
acterizations of the marginal distributions have interest. The design
is nearly always better than the conventionally framed scatterplot.
Range-frames can also present ranges along a single dimension.
Here the historical high and low are shown in the vertical frame.
This is an excellent practice and should be used widely in all sorts
of displays, both scientific and unscientific:
10.0
10.0
8.0
8.0
6.0
6.0
4.0
4.0
1996
1998
2004
2000
2002
2006


## стр. 128

DATA-INK MAXIMIZATION
133
Finally, the entire frame can be turned into data by framing the
1 The terminology follows tradition, for
bivariate scatter with the marginal distribution of each variable.
scatterplots were once calleddot dia-
grams"-for example, in R. A. Fisher's
The dot-dash-plot results.1
Statistical Methods for Research Workers
(Edinburgh, 1925).
(xi,yi)
yi
Xi
The dot-dash-plot combines the two fundamental graphical
designs used in statistical analysis, the marginal frequency distri-
bution and the bivariate distribution. Dot-dash-plots make routine
what good data analysts do already-plotting marginal and joint
distributions together.
An empirical cumulative distribution of residuals on a normal
grid shows the outer 18 terms plus the 3oth term, with all 60
points plotted in the marginal distribution:
20
CuthbertDaniel,Applications of Statistics
to Industrial Experimentation (NewYork,
1976), p. 155.
.05 .1 .2
S66 66 8


## стр. 129

134
THEORYOFDATAGRAPHICS
Similarly, this data-rich graphic of signals from pulsars shows both
Timothy H. Hankins and Barney J.
Rickett, “Pulsar Signal Processing,"in
marginal distributions:
Berni Alder, et al., eds., Methods in
Computational Physics, Volume 14: Radio
Astronomy (New York, 1975), p. 108.
RESOLUTION
CELL
Msec)
125
kHz
111.5MHz
FREQUENCY
Narrowband spectra of individual subpulses.Each point of the intensity
Iq(t) plotted on the right is the sum of the distribution of intensities across the
receiver bandwidth shown in the center.At the top is plotted the spectrum averaged
overthe pulse.In the limit of manythousands of pulses this would showthe receirer
bandpass shape.


## стр. 130

DATA-INKMAXIMIZATION
135
The fringe of dashes in the dot-dash-plot can connect a series of
bivariate scatters in a rugplot (since it resembles a set of fringed
rugs--and covers the statistical ground):
Reflecting the one-dimensional projections from each scatter, the
dashes encourage the eye to notice how each plot filters and trans-
lates the data through the scatter from one adjacent plot to the
next. Sometimes it is useful to think of each bivariate scatter as the
imperfect empirical representation of an underlying curve that
transforms one variable into another. In the rugplot, the sequence
of variables can wander off as appropriate. The quantitative history
of a single observation can be traced through a series of one- and
two-dimensional contexts.


## стр. 131

136
THEORYOFDATAGRAPHICS
Conclusion
.. The first part of a theory of data graphics is in place. The idea, as
described in the previous three chapters, is that most of a graphic's
ink should vary in response to data variation. The theory has
something to say about a great variety of graphics-workaday
scientific charts, the unique drawings of Roger Hayward, the
exemplars of graphical handbooks, newspaper displays, computer
graphics, standard statistical graphics, and the recent inventions of
Chernoff and Tukey.
The observed increases in efficiency, in how much of the graphic's
ink carries information, are sometimes quite large. In several cases,
the data-ink ratio increased from .1 or .2 to nearly 1.o. The trans-
formed designs are less cluttered and can be shrunk down more
readily than the originals.
But, are the transformed designs better?
(1) They are necessarily better within the principles of the theory,
for more information per unit of space and per unit of ink is dis-
played. And this is significant; indeed, the history of devices for
communicating information is written in terms of increases in
efficiency of communication and production.
(2) Graphics are almost always going to improve as they go
through editing, revision, and testing against different design op-
tions. The principles of maximizing data-ink and erasing generate
graphical alternatives and also suggest a direction in which revi-
sions should move.
(3) Then there is the audience: will those looking at the new
designs be confused? Some of the designs are self-explanatory, as
in the case of the range-frame. The dot-dash-plot is more difficult,
although it still shows all the standard information found in the
scatterplot. Nothing is lost to those puzzled by the frame of dashes,
and something is gained by those who do understand. Moreover,
it is a frequent mistake in thinking about statistical graphics to
underestimate the audience. Instead, why not assume that if you
understand it, most other readers will, too? Graphics should be as
intelligent and sophisticated as the accompanying text.
(4) Some of the new designs may appear odd, but this is probably
because we have not seen them before. The conventional designs
for statistical graphics have been viewed tlhousands of times by
nearly every reader of this book; on the other hand, the range-
frame, the dot-dash-plot, the white grid, the quartile plot, the
rugplot, and the half-face just a few times. With use, the new
designs will come to look just as reasonable as the old.


## стр. 132

DATA-INK MAXIMIZATION
137
Maximizing data ink (within reason) is but a single dimension of
a complex and multivariate design task. The principle helps con-
duct experiments in graphical design. Some of those experiments
will succeed. There remain, however, many other considerations
in the design of statistical graphics-not only of efficiency,
but also of complexity, structure, density, and even beauty.


## стр. 133

Multifunctioning Graphical Elements
The same ink should often serve more than one graphical purpose.
A graphical element may carry data information and also perform
a design function usually left to non-data-ink. Or it might show
several different pieces of data. Such multifunctioning graphical
elements, if designed with care and subtlety, can effectively display
complex, multivariate data.1
1 The idea of double-functioning ele-
Consider, for example, the multifunctioning blot of the blot
ments appears in architectural criticism;
see Robert Venturi, Complexity and Con-
map. It simultaneously locates the geographic unit on a two-
tradiction in Architecture (New York,
dimensional surface, describes the shape of the geographic unit,
second edition, 1977), ch. 5. Venturi in
and indicates the level of the variable displayed by color or inten-
turn cites Wylie Sypher, Four Stages of
Renaissance Style (Garden City, N.Y.,
sity of shading. That is a great deal of information for a small
1955).
patch of ink-and the different pieces of information are not
confounded and mixed together.
In contrast, the conventional graphical frame performs only a
modest design function, the separation of the grid and data mea-
sures from the labels. And it is a place to hang the grid ticks. With
all that ink doing so little, it is a prime candidate for mobilization
as a double-functioning graphical element. Hence the range-frame,
the quartile frame, and the dot-dash-plot.
The principle, then, is:
Mobilize every graphical element, perhaps
several times over, to show the data.
The danger of multifunctioning elements is that they tend to
generate graphical puzzles, with encodings that can only be broken
by their inventor. Thus design techniques for enhancing graphical
clarity in the face of complexity must be developed along with
multifunctioning elements.
Data-Built Data Measures
The graphical element that actually locates or plots the data is the
data measure. The bars of a bar chart, the dots of a scatterplot, the
dots and dashes of a dot-dash-plot, the blots of a blot map are
data measures. The ink of the data measure can itself carry data;
for example, the dots of the scatterplot can take on different
shadings in response to a third variable.


## стр. 134

140
THEORYOFDATAGRAPHICS
Building data measures out of the data increases the quantitative
detail and dimensionality of a graphic. The stem-and-leaf plot
constructs the distribution of a variable with numbers themselves:
lea 006 = 610
098766562
97719630
69987766544422211009850
876655412099551426
9998844331929433361107
97666666554422210097731
898665441077761065
98855431100652108073
653322122937
377655421000493
10
0984433165212
Stem-and-leaf displays:
11
4963201631
heights of 218 volcanoes, unit 100 feet.
12
45421164
13
47830
14
00
15
676
16
52
17
92
18
19|3=19,300 feet
39730
The idea of making every graphical element effective was behind
the design of the stem-and-leaf plot. In presenting his invention,
John Tukey wrote: “If we are going to make a mark, it may as well
be a meaningful one. The simplest-and most useful--meaningful
mark is a digit."2
2"Some Graphic and Semigraphic Dis-
Here, too, the data form the data measure. Note the bimodal
plays, in T. A. Bancroft, ed., Statistical
Papers in Honor of George W. Snedecor
distribution in the histogram of college students arranged by height.
(Ames,Iowa,1972),p.296.
Brian L. Joiner, “Living Histograms,"
International Statistical Review,43 (197$),
339-340. But, for further developments,
see Mark F. Schilling, Ann E. Watkins,
and William Watkins, “Is Human Height
Bimodal?" The American Statistician, 56
(August 2002), 223-229.


## стр. 135

MULTIFUNCTIONINGGRAPHICALELEMENTS
141
A distinguished graphic that builds data measures out of data was
Leonard P. Ayres, The War with Ger-
designed by Colonel Leonard P. Ayres for his statistical history of
many (Washington, D.C., 1919), p.102,
World War I, a book with several notable graphics all done by
typewriter and rule. Constructing the data measures out of each
American division's name (a numerical designation) turns what
might have been a routine time-series into an elegant display. (Note
that the cumulative design depends on the fact that none of the
divisions returned before October 1918.) The triple-functioning
data measure shows: (1) the number of divisions in France for
each month, June 1917 to October 1918; (2) what particular divi-
sions were in France in each month; and (3) the duration of each
division's presence in France.
38
31
34
86
86
84
87
28
40
40
40
39
39
39
88
88
88
t8
81
85
85
85
36
36
36
36
91
91
T6
91
79
79
79
79
76
76
76
29
29
29
29
29
90
06
90
90
90
92
92
92
92
89
68
89
68
83
83
83
88
78
78
78
78
78
80
80
80
80
80
80
30
80
30
30
30
33
33
33
38
27
27
27
28
28
28
28
28
28
85
85
35
35
35
82
82
82
82
82
82
??
55
32
32
32
32
32
32
32
32
32
41
41
41
41
41
41
41
41
41
42
42
42
42
42
42
42
42
42
42
42
42
42
26
26
26
26
26
26
26
26
26
26
26
26
26
521-
21
21
21
21
11
des Say tar m
Oct Hov
Deo Jan Peb
Yar
Apr
Hay Jum
Jul
Aug
des
Oot
1917
1918


## стр. 136

142
THEORYOFDATAGRAPHICS
Encoding of data measures can be far more elaborate. The
3Herman Chernoff, “"The Use of Faces
plotted points here are Chernoff faces, which reduce well, main-
to Represent Points in k-Dimensional
Space Graphically," Journal of the Amer-
taining legibility even with individual areas of .os square inches
ican Statistical Association 68 (June 1973),
as shown.3 The analyst would observe the standard X-Y scatter-
361-368. For an application of faces lo-
cated over two dimensions, see Howard
plot and then turn to the within-scatter detail, seeking clusters of
Wainer and David Thissen, "Graphical
similar observations over the X-Y plane. Outlying faces and those
Data Analysis," Annual Review of Psy-
inconsistent with others in the neighborhood-they are, of course,
chology, 32 (1981), 191-241,
strangers-should be identified by observation number or name.
A stranger
With cartoon faces and even numbers becoming data measures,
we would appear to have reached the limit of graphical economy
of presentation, imagination, and, let it be admitted, eccentricity.


## стр. 137

MULTIFUNCTIONINGGRAPHICALELEMENTS
143
4 For a remarkable OTsOG-like tour of
Herbert (1593-1633), which uses space-the length of each line-
the many typographical variant shapes
of "Easter Wings" in its long publication
to depict quantity, all done 1so years before Playfair.4 The lines
history, see the essay“"FIAT fLUx," by
double-function: the longer lines describe wealth, plenty, largesse,
"Random Cloud" in Randall McLeod,
and rising to fight; shorter lines tell of poverty and becoming
ed., Crisis in Editing: Texts of the English
Renaissance (New York, 1994), 61-172.
“"most thinne"'; and lines of intermediate length indicate transition
and change (decaying, rising, combining, becoming):
Easter-wings.
Though foolishly he lost the same,
Decaying more and more,
Till  he became
Most poore:
With thee
O let me rise
As larks, harmoniously,
And sing this day thy victories :
Then shall the fall further the flight in me.
My tender age in sorrow did beginne:
And still with sicknesses and shame
Thou didst so punish sinne,
That I became
Most thinne.
Withthee
Let me combine
And feel this day thyvictorie:
For, if I imp my wing on thine,
Afiction shall advance the fight in me.
And the typographical delight of the statistician W. J. Youden:
THE
NORMAL
LAWOFERROR
STANDBOUTINTHE
EXPERIENCEOFMANKIND
ASONEOFTHEBROADEST
GENERALIZATIONSOFNATURAL
PHILOSOPHY+ITSERVESABTHE
GUIDINGINSTRUMENTIN RESEARCHES
INTHEPHYSICALANDBOCIALSCIENCESAND
INMEDICINEAGRICULTUREANDENGINEERING+
ITISANINDISPENSABLETOOLFORTHEANALYSIBANDTHE


## стр. 138

144
THEORYOFDATAGRAPHICS
Finally, this graphical pun: the visual data as the data measure,
Redrawn from A. R. Lauer,“Psycho-
as in the living histogram. The chart shows how states once dif-
logical Factors in Effective Traffic Con-
trol Devices," Trafic Quarterly, 5
fered in their engineering standards for painting lane stripes on
(January 1951), 94.
road pavement. Some states marked the road lanes with short
dashes and long gaps; others used only solid lines. Portrayed in
the graphic is the actual physical pattern painted on the road, with
48 U.S. states ordered by the length of the painted mark:
100
50
150
200
250
300
350
California
Missouri
Minnesota
Alabama
Arizona
Colorado
Florida
Georgia
Kentucky
Louisiana
Maine
Massachusetts
Mississippi
Nebraska
Nevada
New Hampshire
New Mexico
New York
North Carolina
Oregon
Pennsylvania
Washington
Delaware
lowa
Wyoming
Connecticut
Vermont
Wisconsin
Rhode Island
Kansas
West Virginia
Idaho
 Michigan
Arkansas
North Dakota
Maryland
Montana
Virginia
South Carolina
New Jersey
Illinois
Indiana
Ohio
Oklahoma
South Dakota
Tennessee
Texas
Utah


## стр. 139

MULTIFUNCTIONINGGRAPHICALELEMENTS
145
Data-Based Grids
Very occasionally the grid can report directly on the data. This
grid is formed by the location of measurement instruments; the
plain dots register a zero reading, in contrast with the white back-
ground where no readings were taken. Erasing the grid would
erase measured data (rather uneventful, to be sure). Such is not
the case for most grid dots, ticks, and lines.
K. V. Roberts and D. E. Potter, "Mag-
netohydrodynamic Calculations,in
Berni Alder, et al., eds., Methods in
Computational Physics: Volume 9, Plasma
Physics (New York, 1970), p. 402.
The arrangement of data in this table-graphic yields an internal
grid, a rare example of data as grid:
MID-PARENTS
ADULT CHILDREN
their Heights , and Deviations from 68tinches.
69
70
68
65
66
Heights Deviates
73
+2
+3
-1
+1
-3
-2
inches
-4
inches
*4
72
+3
71-
+2
70
+1
69
10
12
10
68
13
10
67 -
Karl Pearson, The Life, Letters and La-
66
bours of Francis Galton (Cambridge,
1930), vol. III-A, 14.


## стр. 140

146
THEORYOFDATAGRAPHICS
30
20
29
32
14
33
1783
TheUnitedStates inNorthAmerica
(Mitchell Map)
Below is a modem map on the Mercator projection showing the configuration of the eastern portion of North
America, with major drainage features. The Jabeled grid is an arbitrary one, however, designed to facilirate com-
parison between present-day knowledge of the geography of North America and the state of knowledge that existed
in the mid-i8th century when John Mitchell made the famous map (simplified and re-drawn here about 1/s the
width of the original) on which the original boundaries of the United States were marked in 178. In order to show
Since cach labeled square on the Mitchell map has a counterpart on che modern map, the relative stretching. com-
pressing, and rwisting of the earth surface on the Mitchell map can be perceived.
1112N3
1920212223242526272829303132333435
1975
The Uaited States in North America
Boundary line, Treaty of Paris, 1783
Modern boundary berween Canada and Uaited States
Here the grid is the element of interest, rather than the map.
Lester J. Cappon, Barbara Bartz Petche-
nik,and JohnHamilton Long,Atlas of
Early American History (Princeton, 1976),
p. 58.


## стр. 141

MULTIFUNCTIONINGGRAPHICALELEMENTS
147
The grid that follows presents the data on the surface of the rock;
PhilipE.Converse,“Religion and Pol-
on the sides, the grid is conventional. The two displays compare
itics: The 196o Election," in Angus
Campbell,PhilipE.Converse,Warren
the effect of religion, taking into account party affiliation, on a
E.Miller,andDonaldE.Stokes,Elections
person's vote for president in 1956 and in 196o (when a Catholic
and the Political Order (New York,
1966), 102-103.
ran for president). Note there is no reliable slope associated with
religion in 1956, once party is controlled; in 196o, a systematic
effect is found. Reading the slopes in the other direction shows the
persistent effect of party in both elections:
100%
1956
75%
100%
50%
75%
25%
50%
0%
Catholic
25%
0%
100%
Strong
Weak
Weak Strong
Protestant
Independent
Democrat
Republican
1960
Partyldentification
75%
100%
50%
Democratic percentage of the two-party vote
75%
25%
50%
25%
Catholic
0%
Strong
Weak
Weak
Strong
Democrat
Independent
Republican
PartyIdentification


## стр. 142

148
THEORYOFDATAGRAPHICS
Playfair tied the grid to the data in his skyrocketing debt graphic
Although the implicit plotting coordinates are based on regular
intervals, the vertical grid lines in the published version are irreg-
ularly spaced, keyed to significant events. The data-based grid is
a shrewd graphical device, serving rather than fighting with the
data. It is a technique underused in contemporary graphical work.
Mlli
End of Anerrcan We
270
atton
260
250
BRITAINfomtheREVOLUTION
240
totheCndiheMaruith
230
AMERIC
220
210
Epd gf Contir
200,
280
160
End of the SpapishWar
150
140
130
degpron o George
120
lcehpzon of Geonge n
RevolutiomdttheAccefsiomof
100,
peefironof pueenArn
60
60
40
30
20
2688
1701
374
173g
174817552962
1727
1775
1784


## стр. 143

MULTIFUNCTIONINGGRAPHICALELEMENTS
149
Double-Functioning Labels
Data-based coordinate lines lead to data-based labels, as, for example,
at the bottom of Playfair's debt graphic. Again, the issue is the
same: why not use the ink to show data? Beginning with conven-
tionally labeled frame
10
20
30
40
and erasing to the range-frame
30
10
20
40
leaves those lonely ticks and numbers out on the tails, working to
help the eye get a better reading on where the line of the range-
frame ends. But that job can be done better by investing the same
ink in data: rather than showing the minimum round number
and the maximum round number at the ends of the frame, show
the actual minimum and maximum realized in the data:
10
20
30
37
With its greater precision and two tick-marks less of non-data-
ink, the range-frame with range-labels is superior to the range-
frame with round number labels. Both improve on the standard,
passive frame.
Numbers also double-function when used both to name things
(like an identification number) and to reflect an ordering. In this
graphic (in which the circled numbers fail to double-function),
each number identifies a particular study of the thermal conduc-
tivity of tungsten, ordered alphabetically by the last name of the
first author. If that list were ordered by date of publication in-
stead, then the code would also indicate the time order in which


## стр. 144

150
THEORYOFDATAGRAPHICS
the various conductivity determinations were made. Thus “i"
C. Y. Ho, R. W. Powell, and P. E. Liley,
would indicate the earliest study, and so on-or, alternatively,
Thermal Conductivity of the Elements: A
Comprehensive Review, supplement no.
“61c" would be the third study published in 1961. Such informa-
1, Journal of Physical and Chemical Ref-
tion has interest, since we could see which of the early studies got
erence Data, 3 (1974), I-692.
the right answer. In addition, the movement of the studies toward
the “"correct"' recommended values could be tracked. This extra
information requires no additional ink.
1.8
THERMAL CONDUCTIVITY OF
1.7
TUNGSTEN
1.6
1.5
20
36
TE1.4
RECOMMENDED
162
76
1.2
28
THERMAL
87
23
69
86
1.0
85
87
60
0.8
166
0.7
PROVISIONAL(liquid)
0.6
M.P. 3660 K
0.5
600
800
1200
3000
3200
3400
200
400
1000
2600
2800
3600
3800
1400
1600
1800
2200
2400
2000
4000
TEMPERATURE,K
In most graphics, the coordinate labels are far from the data
0.15,
measures. Consequently the eye of the viewer must move back
and forth between the path formed by the data and the coordinate
oro
positions arrayed along the margins of the graphic. Sometimes this
eye-work can be eliminated entirely by turning the coordinate
SO0
labels into data measures, another double-functioning maneuver.
Take the example from the style sheet of the Journal of the Amer-
ican Statistical Association:
10
15


## стр. 145

MULTIFUNCTIONINGGRAPHICALELEMENTS
151
The grid increments of the X-axis are relocated upward to mark
the path of the data:
.15
.10
.05
10 11 12 13 14 15
.00
And since the issue in this display is the probability at each integer
value, the round-number Y-scale is replaced by exact values:
.177
.114
.075
.052
.034
.025
.004
10 11 12 13 14 15
.002
The Y-scale now resembles the dashes of the dot-dash-plot, with
the vertical column of data-positioned numbers serving as the
dashes to indicate the marginal distribution.


## стр. 146

152
THEORYOFDATAGRAPHICS
The method of data-based markers for the marginal distribu-
tions suggests a further enhancement of the dot-dash-plot:
20.3
15.2
14.6
11.3
10.1
8.4
5.1
Now the numbers in the margin eliminate the standard frame
and even a range-frame, replace the coordinate ticks, show the
marginal distribution of both variables, and record the exact values
of the two measurements made on each unit of observation. This
graphical arrangement performs better for smaller data sets (say 30
observations or less) and when a fine level of detail is required.
Finally, a striking design with data-based labels:
Designed by Carol Moore, Corporate
Annual Reports, Inc.,inWalterHerdeg,
Graphis/Diagrams(Zurich,1976),p.23.


## стр. 147

MULTIFUNCTIONINGGRAPHICAL ELEMENTS
153
Puzzles and Hierarchy in Graphics
The complexity of multifunctioning elements can sometimes turn
data graphics into visual puzzles, crypto-graphical mysteries for
the viewer to decode. A sure sign of a puzzle is that the graphic
must be interpreted through a verbal rather than a visual process.
For example, despite its clever and multifunctioning data measure,
formed by crossing two four-color grids, this is a puzzle graphic.
Deployed here, in a feat of technological virtuosity, are 16 shades
of color spread on 3,os6 counties, a monument to a sophisticated
5The technique is described in Vincent
verbally, not visually. Over and over, the viewers must run
P.Barabba and Alva L.Finkner,"The
Utilization of Primary Printing Colors
little phrases through their minds, trying to maintain the right
in Displaying More than One Variable,"
inBureau of the Census, Technical Paper
let's see, purple represents counties where there are both high levels
No.43,Graphical Presentationof Statistical
Information (Washington, D.C., 1978),
of male cardiovascular disease mortality and 11.6 to s6.o percent
14-21.Themaps areassessed inHoward
of the households have more than 1.o1 persons per room.
Wainer and C. M. Francolini, “An
Empirical Inquiry Concerning Human
 . What does that mean anyway? . . . And the yellow-green
Understanding of Two-Variable Color
counties. . . ." By contrast, in a non-puzzle graphic, the transla-
Maps, American Statistician, 34 (1980),
81-93.
tion of visual to verbal is quickly learned, automatic, and implicit
-so that the visual image fows right through the verbal decoder
initially necessary to understand the graphic. As Paul Valery wrote,
"Seeing is forgetting the name of the thing one sees."
PERCENT
827.79
938.51
927,78
PER
000


## стр. 148

154
THEORYOFDATAGRAPHICS
Color often generates graphical puzzles. Despite our experiences
with the spectrum in science textbooks and rainbows, the mind's
eye does not readily give a visual ordering to colors, except pos-
sibly for red to reflect higher levels than other colors, as in the
hot spots of the cancer map. Attempts to give colors an order
result in those verbal decoders and the mumbling of little mental
phrases again--indeed, even mnemonic phrases about the phrases
required for graphical decoding:
A method of coloring ingenious in idea but not very satisfactory
in practice was used by L. L. Vauthier. It was called the
mountain-to-the-sea method. White was used for the repre-
sentation of the greatest intensity of the fact because it indicated
the summit of a mountain with its eternal snow, next came
6 H. Gray Funkhouser, “Historical De-
green representing the forests farther down the slopes, then
velopment of the Graphical Representa-
yellow for the grain of the plains, and finally for the minimum
tion of Statistical Data, Osiris, 3 (1937),
326, who cites E. Cheysson, “Les mé-
the blue of the waters at sea level.6
thodes de statistique graphique a I'Expo-
sition universelle de 1878, Journal de la
Because they do have a natural visual hierarchy, varying shades of
Sociéte de Statistique de Paris, 19 (1878),
gray show varying quantities better than color. Ten gray shades
331.
worked effectively in the galaxies map:
The success of gray compared to the visually more spectacular
color gives us a lead on how multifunctioning graphical elements
can communicate complex information without turning into puz-
zles. The shades of gray provide an easily comprehended order to
the data measures. This is the key. Central to maintaining clarity
in the face of the complex are graphical methods that organize and
order the fow of graphical information presented to the eye.
How can graphical architecture promote the ordered, sequenced,
hierarchical fow of information from the graphic to the mind's
eye? How can the data-information be arranged so that the viewer
is able to peel back layer after layer of data from a graphic?
Multiple layers of information are created by multiple viewing
depths and multiple vieiwing angles.


## стр. 149

MULTIFUNCTIONING GRAPHICALELEMENTS
155
Graphics can be designed to have at least three viewing depths:
(1) what is seen from a distance, an overall structure usually aggre-
gated from an underlying microstructure; (2) what is seen up close
and in detail, the fine structure of the data; and (3) what is seen
implicitly, underlying the graphic-that which is behind the graphic.
Look at all the different levels of detail created by this population
density map of the United States, a glory of modern cartography
prepared by the Bureau of the Census. Each dot, except in urban
centers, represents soo people. Note the corridors connecting the
major urban complexes; the effects of landforms on the population
distribution (the central valley of California, the valleys and ridges
of Appalachia, and the clusters along rivers); and the small towns
along the highways, linked like a string of pearls. The map arrays,
in effect, some 4oo,ooo points on its implicit grid.
Different visual angles for different aspects of the data also or-
ganize graphical information. Each separate line of sight should
remain unchanging (preferably horizontal or vertical) as the eye
watches for data variation off the flat of the line of sight. For mul-
tivariate work, several clear lines can be created. Recall Ayres'
display of American divisions in France. Even with its complex,
interwoven data, the graphic is not a puzzle. Three separate visual
angles make the flow of information coherent: the profile of the
horizon for the upward-moving time-series, the vertical for the
composition of the bar, and the horizontal for each division's stay.
Thus while every drop of ink serves three different data display
functions, each of the three comes to the eye with its own inde
pendence and integrity.
77
26
26
Jm Jul ang
Sep
Mar
Jm
Bey
ipr
Oot
1917
1918


## стр. 150

Popuitinn Csuuthon
Uibanamdumlin
thaliniindstes
1OT0
CAN OHHANON


## стр. 151

THEORYOFDATAGRAPHICS
1970
1979
Current Receipts of Government as a
$7.4
Sweden
Percentage of Gross Domestic
Product, 1970 and 1979
5s.8
Netherlands
$2.2
Norway
Sweden
46.9
Netherlands
43.4
44.0
France
Norway
43.5
43.2
Belgium
42.9
Germany
Britain
40.7
France
39.0
39.0
Britain
38.2
Finland
Germany
37.5
35.8
Canada
Belgium
35.2
35.7
Italy
Canada
35.2
Finland
34.9
33.2
Switzerland
32.5
United States
Italy
30.6
30.4
Greece
United States
30.3
27.1
Spain
Greece 26.8
26.6 Japan
Switzerland
26.5
Spain
22.5
Japan
20.7


## стр. 152

MULTIFUNCTIONINGGRAPHICALELEMENTS
159
Similarly, this table-graphic organizes data for viewing in several
directions. The chart, when read vertically, ranks 15 countries by
government tax collections in 1970 and again in 1979, with the
names spaced in proportion to the percentages. Across the columns,
the paired comparisons show how the numbers changed over the
years. The slopes are also compared by reading down the collec-
tion of lines, and lines of unusual slope stand out from the overall
upward pattern. The information shown is both integrated and
separated: integrated through its connected content, separated in
that the eye follows several different and uncluttered paths in look-
ing over the data:
Such an analysis of the viewing architecture of a graphic will help
in creating and evaluating designs that organize complex
information hierarchically.


## стр. 153

I want to reach that state of condensation of sensations
which constitutes a picture.
Henri Matisse


## стр. 154

Data Density and Small Multiples
Our eyes can make a remarkable number of distinctions within a
small area. With the use of very light grid lines, it is easy to
locate 625 points in one square inch or, equivalently, 10o points
in one square centimeter.
Or consider how an 8o by 8o grid over a square inch-about 30
by 3o over a square centimeter-divides the space:1
With the help of considerable redundancy and context, our eyes
make fine distinctions of this sort all the time. Measurement instru-
25,281 distinctions
ments used in engineering, architectural, and machine work are
engraved with scales of 2o increments to the centimeter and so
to the inch. Or consider the reading of fine print. The type in the
U.S. Statistical Abstract is set at 12 lines per vertical inch, with each
1 A square grid formed on each side by
line running at about 23 characters per inch for a maximum den-
n parallel black and n-1 parallel white
sity of 276 characters per square inch. The actual density, given
lines contains n2 intersections of two
black lines (corners of squares), (n-1)2
the white space, is in this case 18s characters per square inch or
intersections of two white lines (white
squares),and 2n(n-1)intersections ofa
28 per square centimeter.
black and white line (sides of squares),
foratotal of (2n-1)2lineintersections
or distinct locations.
N0.1450.STEELPRODUCTS—NETSHIPMENTS,BYMARKETCLASSES:1960 TO1978
[In thousands of short tons.Comprises carbon,alloy, and stainless steei.""N.e.c."means not elsewhere classifed]
1960
1965
1970
1973
1974
1975
1976
MARKET CLASS
1977
1978
71,149
92,666
90.798
Total 1
111,430
109,472
79,957
89,447
91,147
97,935
Steel for converting and processing.
2,928
3,255
4,036
3,932
3,443
4,714
4,486
3.679
4,612
1,250
Independent forgers, n.e.c.
1,048
1.213
1,339
841
1,098
952
866
1,192
1,234
1,005
1,331
675
912
1,071
1,278
848
Industrial fasteners
870
Steel service centers, distributors.
12,700
11,125
14,813
16,025
20,383
20,400
14,615
15,346
17,333
9,664
11,836
8,913
10,731
11,360
8,119
7,508
7,553
Construction,incl.maintenance.
9,612
3,602
4,440
6,459
6,249
5,018
3,927
4,502
Contractors'products.
4,500
3,480
14,610
20,123
14,475
23,217
18,928
15,214
21,351
21,490
Automotive.
21,253
2,525
3,805
3,098
3,228
3,417
3,152
3,056
Rail transportation
3,238
3,549
Freight cars, passenger cars,
1,763
2,875
2,005
1,997
2,097
1,794
1,428
1.709
locomotives
2.188
930
Rails and all other
1,093
1,231
1,320
1,358
762
1,628
1,529
1,361
622
Shipbuiiding and marine equip.
1,051
859
1,019
1,413
696
1,339
869
845
69
63
Aircraftandaerospace
78
94
56
69
59
79
60
1,936
3,550
1,759
3,405
4,210
4, 171
2,653
3,650
Oil and gas industries.
4,140
534
288
392
486
Mining,quarrying,and iumbering.
497
596
644
536
508
1,003
1,483
1,126
1,772
1,859
1,429
1,784
1,743
Agricultural, incl.machinery..
1,805
Machinery,industrial equip., toos
3,958
5.873
6,440
5,173
5,180
5,566
5,169
6,351
5,992
2.078
2,985
2,694
3,348
3,242
129'2
2,639
2,173
Electrical equipment.
2,811
Appliances, utensils, and cutlery..
2,179
2,747
1,653
1,760
2,412
1,950
2,129
2,160
2,094
2,179
1,941
1,846
1,959
1,778
1,990
1:390
1,813
Otherdomestic commercial equip.
1.889
Containers,packaging,shipping.
6,429
7,331
7,775
8,218
7,811
6,053
6,914
6,714
6,595
5, 867
6,239
6, 070
4,859
5,290
4,976
5,173
Cans and closures.
4,950
289
1:222
918
654
405
219
193
Ordnanceandothermilitary.
165
207
2,078
5,985
3, 138
3,961
1,076
Exports (reporting companies only)
2,563
1,755
1,839
1,224
U.S. Bureau of the Census, Statistical
I Total includes nonclassifed shipments,and, beginning 1970,data include estimates for a_relatively small
Abstract of the United States: 1979 (Wash-
?Bolts, nuts, rivets, and'screws.
 Includesrailways,rapid transit systems, railroad rails, trackwork, and equipment.
ington, D.C., 1979), P. 822.


## стр. 155

162
THEORYOFDATAGRAPHICS
Maps routinely present even finer detail. A cartographer writes
2D.P.Bickmore,“The Relevanceof
that “the resolving power of the eye enables it to differentiate to
Cartography," in John C. Davis and
Michael J. McCullagh, eds., Display and
o.1 mm where provoked to do so. Clearly, therefore, conciseness
Analysis of Spatial Data (London, 1975),
is of the essence and high resolution graphics are a common
p.331.
denominator of cartography."2 Distinctions at o.1 mm mean
254 per inch.
How many statistical graphics take advantage of the ability of the
eye to detect large amounts of information in small spaces? And
how much information should graphics show? Let us begin by
considering an empirical measure of graphical performance, the
data density.
Data Density in Graphical Practice
The numbers that go into a graphic can be organized into a data
matrix of observations by variables. Taking into account the size
of the graphic in relation to the amount of data displayed yields
the data density:
number of entries in data matrix
data density of a graphic =- !
area of data graphic
Data matrices and data densities vary enormously in practice.
At one extreme, this overwrought display (originally printed in
five colors) presents a data matrix of four entries, the names and
the numbers for the two bars on the right. The left bar is merely
the total of the other two. The graph covers 26.5 square inches
(171 square centimeters), resulting in a data density of .15 num-
bers per square inch (.o2 numbers per square centimeter), which
is thin indeed.


## стр. 156

DATADENSITYANDSMALLMULTIPLES
163
Percent
-35
30
25
-20
15
10
TOTAL
In college
In adult
PARTICIPATION
oruniversity
education
Executive Ofice of the President, Ofice
of Management and Budget, Social
Indicators, 1973 (Washington, D.C.,
1973), p. 86.


## стр. 157

164
THEORYOFDATAGRAPHICS
The exemplar from the JASA style sheet comes in at a light-
weight 3.8 numbers per square inch (o.6 numbers per square cen-
timeter) and a small data matrix of 32 entries:
AVERAGEPROBABILITY
0.15
0.05.
10
15
In contrast, the New York weather history, in this reduced
version, does very well at 181 numbers per square inch (28 per
square centimeter):
NEWYORKCITY'SWEATHERFOR1980
HIGHJuly21:102
LINEINDICATES
NORMALHIGH
LINEINDICATES
NORMALLOW
LOW
DEC
PRECIPITATIONININCHES


## стр. 158

DATADENSITYANDSMALLMULTIPLES
16s
An annual sunshine record reports about 1,ooo numbers per
F. J. Monkhouse and H. R. Wilkinson,
square inch (16o per square centimeter):
Maps andDiagrams(London, third
edition,1971),pp.242-243.
SEPTEMBER
NOVEMBER
OCTOBER
FEBRUARY
DECEHBER
The visual metaphor corresponds appropriately to the data if the
image is reversed, so that the light areas are the times when the
sun shines:


## стр. 159

166
THEORYOFDATAGRAPHICS
JacguesBertin,SemiologieGraphique
(Paris,secondedition,1973),p.152.
This map (27 square inches, 175 square centimeters) shows the
location and boundaries of 3o,ooo communes of France. It would
require at least 240,o00 numbers to recreate the data of the map
(30,000 latitudes, 30,00o longitudes, and perhaps six numbers
describing the shape of each commune). Thus that data density
is nearly 9,o0o numbers per square inch, or 1,40o numbers per
square centimeter.
The new map of the galaxies locates 2,275,328 encoded rectangles
on a two-dimensional surface of 61 square inches (390 square
centimeters). Each rectangle represents three numbers (two by its
location, one by its shading), yielding a data density of 110,o00
numbers per square inch or 17,ooo numbers per square centimeter.
That is the current record.


## стр. 160

DATA DENSITY AND SMALL MULTIPLES
167
Data Density and the Size of the Data Matrix:
Publication Practices
The table shows the data density and the size of the data matrix
for graphics sampled from scientific and news publications. At least
20 graphics from each publication were examined.
The table records an enormous diversity of graphical performances
both within and between publications. A few data-rich designs
appear in nearly every publication. The opportunity is there but
it is rarely exploited: the average published graphic is rather thin,
Data Density and Size of Data Matrix,
Statistical Graphics in Selected Publications, Circa 1979-1980
Data Density
(Numbers per square inch)
Size of Data Matrix
median minimum maximum
median minimum maximum
Nature
48
177
15
362
3780
115
27
200
10
Journal of the Royal
1460
Statistical Society, B
21
44
109
26
Science
316
135
28
19
154
Wall Street Journal
788
42
18
31
96
Fortune
156
18
122
50
The Times (London)
440
17
167
46
150
Journal of the American
1600
Statistical Association
29
13
113
Asahi
15
472
923
12
t8
New England Journal
3600
of Medicine
51
36
The Economist
192
11
66
Le Monde
17
312
74
46
Psychological Bulletin
420
14
39
53
Journal of the American
735
Medical Association
13
35
New York Times
580
12
32
14
Business Week
96
23
13
Newsweek
96
96
12
25
Annuaire Statistique
540
de la France
14
69
46
Scientific American
652
Statistical Abstract of
23
164
the United States
10
16
American Political
40
Science Review
Pravda
0.1
0.2
20


## стр. 161

168
THEORYOFDATAGRAPHICS
based on about so numbers shown at the rate of 1o per square
inch. Among the world's newspapers, the Wall Street Journal, The
Times (London), and Asahi publish data-rich graphics, with data
densities equal to those of the Journal of the American Statistical
Association. Most of the American papers and magazines, along
with Pravda, publish less data per graphic than the major papers
of other industrialized countries.
Very few statistical graphics achieve the information display
rates found in maps. Highly detailed maps portray 100,o0o to
1so,ooo bits per square inch. For example, the average U.S.
Geological Survey topographic quadrangle (measuring 17 by 23
inches) is estimated to contain over 1oo million bits of informa-
tion, or about 2s0,o00 per square inch (40,o0o per square
centimeter).3 Perhaps some day statistical graphics will perform
3 Morris M. Thompson, Maps for America
as successfully as maps in carrying information.
(Washington, D.C., 1979), p. 187.
High-Information Graphics
Data graphics should often be based on large rather than small
data matrices and have a high rather than low data density. More
information is better than less information, especially when the
marginal costs of handling and interpreting additional information
are low, as they are for most graphics. The simple things belong
in tables or in the text; graphics can give a sense of large and
complex data sets that cannot be managed in any other way. If
the graphic becomes overcrowded (although several thousand
numbers represented may be just fine), a variety of data-reduction
techniques-averaging, clustering, smoothing-can thin the num-
bers out before plotting.4 Summary graphics can emerge from
4 Paul A. Tukey and John W. Tukey,
high-information displays, but there is nowhere to go if we begin
"Summarization: Smoothing; Supple-
with a low-information design.
mented Views, in Vic Barnett, ed.,
Interpreting Multivariate Data (Chichester,
Data-rich designs give a context and credibility to statistical
England, 1982), ch. 12; and William S.
evidence. Low-information designs are suspect: what is left out,
Cleveland, “Robust Locally Weighted
what is hidden, why are we shown so little? High-density graphics
Regression and Smoothing Scatterplots,"
Journal of the American Statistical Associa-
help us to compare parts of the data by displaying much information
tion, 74 (1979), 829-836.
within the view of the eye: we look at one page at a time and the
more on the page, the more effective and comparative our eye
can be.5 The principle, then, is:
5It is suggested in the analysis of x-ray
filims to“"search a reduced image so that
the whole display can be perceived on
Maximize data density and the size of the data
at least one occasion without large eye
matrix, within reason.
movement." Edward Llewellyn
Thomas, "Advice to the Searcher or
High-information graphics must be designed with special care. As
What Do We Tell Them?in Richard
A. Monty and John W. Senders, eds.,
the volume of data increases, data measures must shrink (smaller
Eye Movements and Psychological Processes
dots for scatters, thinner lines for busy time-series). The clutter of
(Hillsdale, NJ., 1976), p. 349.


## стр. 162

DATADENSITYANDSMALLMULTIPLES
169
chartjunk, non-data-ink, and redundant data-ink is even more
costly than usual in data-rich designs.
The way to increase data density other than by enlarging the data
matrix is to reduce the area of a graphic. The Shrink Principle has
wide application:
Graphics can be shrunk way down.
Many data graphics can be reduced in area to half their currently
published size with virtually no loss in legibility and information.
For example, Bertin's crisp and elegant line allows the display of
Jacques Bertin, Semiologie Graphique
17 small-scale graphics on a single page along with extensive text.
(Paris, second edition, 1973), p. 214.
Repeated application of the Shrink Principle leads to a powerful
and effective graphical design, the small multiple.
PROBLEMESGRAPHIQUES
POSESPARLESCHRONIQUES
Un total sur deux cases (sur deux ans) doit etre
divise par deux (1).
Un total pour six mois sera multiplie pardeux
dans des cases annuelles,
Courbes trop pointues, reduire F'echelle des Q;
la sensibilite angulaire sinscrit dans une zone
moyenneautourde70o
Si la courbe n'est pas reductible (grandes el
petites variations)employer les colonnes rem-
plies (5).
Courbes trop plates:augmenier I'echelle des Q.
10
Variations tres faibles par rapport au total.
Celui-ci perd de I'importance et le zero peut
etre supprime,a condition que le lecleur voit
sa suppression (9). Le graphique peut etre inter-
prete comme une acceleration si'ctude fine des
variations est necessaire (echelle logarithmique
(10) (v.p.240).
Tres grande amplitude entre les valeurs extre-
mes. Il faut admeltre :
12
1o) Soit de ne pas percevoir les plus petites
11
variations.
20) Soit de ne s'interesser quaux differences
relatives(echelle logarithmique) sans connaitre
laquantiteabsolue.
cchelle
cchelle
3o)'Soit admeltre desperiodes,differentes
×10
dans la composante ordonnee et les traiter a
des echelles 'differenies au-dessus de Iechelle
commune (12).
Cycles tres marques.
Sil'etude porte sur la comparaison des phases
de chaque cycle. il est prererable de decom-
poser (i3) de maniere a superposer les cycles
(14).Laconstructionpolairepeutetre employee.
depreferencedans une formespirale (i5)(ne pas
commencerparun troppetitcercle);pourspec-
taculaire qu'elle soit, elle est moins efficace
que la construction orthogonale.
Courbes annuelles de pluie ou de temperalure.
Un cycle.possede deuxphases(17).pourquoi
n'en offrir qu'une a la perception du specta-
teur? (16).


## стр. 163

170
THEORYOFDATAGRAPHICS
Small Multiples
Small multiples resemble the frames of a movie: a series of graphics,
From video tape by Gregory J. McRae,
showing the same combination of variables, indexed by changes
California Institute of Technology.
The model is described in G.J. McRae,
in another variable. Twenty-three hours of Los Angeles air pol-
W. R. Goodin, and J. H. Seinfeld,
lution are organized into this display, based on a computer gen-
"Development of a Second-Generation
Mathematical Model for Urban Air
erated video tape. Shown is the hourly average distribution of
Pollution.I.ModelFormulation,
reactive hydrocarbon emissions. The design remains constant
Atmospheric Environment, 16 (1982),
through all the frames, so that attention is devoted entirely to
679-696.
shifts in the data:
RCALIAYE HYLEOLAPSUS HE
SKGHR
301-450KG/HR
服6-10KGOHR
鄂451-600KG-HR
41-20KG/H
601-700KG/HR
#21-60KG-0R
701-800KG/HR
61-150KG/HR
801-999KG/198
1S1-300KG/HR
1000+KGHR


## стр. 164

DATADENSITYANDSMALLMULTIPLES
171
These grim small multiples show the distribution of occurrence
Arthur Wiskemann,"Zur Melanoment-
of the cancer melanoma. The sites of 269 primary melanomas are
stehung durch chronische Lichteinwir-
kung," Der Hautarzt, 25 (1974), 21.
recorded, along with the distribution between men and women.
Note the data graphical arithmetic, similar to that of the
multiwindow plot.
Abb. 1. Verteilung von 269 primaren Melanomen auf Kopf
und Hals
Manner
Abb. 2
Frauen
Abb.3
Abb. 2 u. 3. Differenzierung der Melanomverteilung
nachGeschlechtern


## стр. 165

172
THEORYOFDATAGRAPHICS
The effects of sampling errors are shown in these 12 distributions,
Edmond A. Murphy,"One Cause?
each based on a sample of so random normal deviates:
Many Causes? The Argument from the
Bimodal Distribution," Journal of
Chronic Diseases, 17 (1964),309.
15
10
These six distributions show the age composition of herring catches
each year from 1908 to 1913. A tremendous number of herring
were spawned in 1904, and that class began to dominate the 1908
catch as four-year-olds, then the 1909 catch as five-year-olds, and
so on:
Johan Hjort,"Fluctuations in the Great
567891011123件1516
Fisheries of Northern Europe," Rapports
et Proces-Verbaux, 20 (1914), in Susan
1908.
Schlee, The Edge of an Unfamiliar World
(New York, 1973), p. 226.
1909.
1910.
1911.
1912 .
1913.
9 10 11 12 13 14 15 16
This next design compares a complex set of data: shown are the
chromosomes of (from left to right) man, chimpanzee, gorilla,
Jorge J. Yunis and Om Prakash, “The
and orangutan. The similarities between humans and the great
OriginofMan:AChromosomalPic-
torial Legacy," Science, 215 (March 19,
apes are to be noted.
1982), 1527.


## стр. 166

10
11
13
14
15
16
17
18
19
21
20
22


## стр. 167

174
THEORYOFDATAGRAPHICS
And, finally, a visually similar small multiple, the Consumer
Consumer Reports, 47 (April 1982),
Reports frequency-of-repair records for automobiles built from
199-207. Redrawn.
1976 to 1981. This is a particularly ingenious mix of table and
graphic, portraying a complex set of comparisons between man-
ufacturers, types of cars, year, and trouble spots.
O Better than average
O=Muchbetter than average
O- Averege
OWorse than
Trouble Spots
Ford pickup truck 6(2WD)
Chevrolet Malibu,
Ford Granada 6
Datsun 210,B210
Chevrolet Monza 4
Honda Accord
Chevelle 6, V6
76
000000
Air-conditioning
00
Body exterior (paint)
000000
Body exterior (rust)
000000
Body hardware
000000
Body integrity
00000
000000
000
Brakes
000
000000
Ciutch
000000
000000
Driveline
000000
000000
Electrical system (chassis)
000000
000000
Engine cooling
000.00
000000
Engine mechanicai
0.000
00.000
000000
Exhaust system
00.000
000000
000000
Fuel system
000000
Ignition system
000000
000000
000000
000000
Suspension
000000
000
000000
Transmission (manual)
000000
000000
000000
000000
00000
Transmission (automatic)
000000
000000
000000
000000
Trouble Index
000
00000
00000
00000
Cost Index
00000
Mercedes-Benz 300D
Trouble Spots
Toyota Corolla
Suberu (except 4WD)
Volkswagen Rabbit
Plymouth Volare6
Volvo 240 series
5(diesel)
(except Tercel)
76777879
8081
7677
798081
78
79
76
80
81
08
76
78
78
81
00000
Air-conditioning
900
Body exterior (paint)
Body exterior (rusu)
000
00000
00
Body hardware
000
Body integrity
1000
00000
Brakes
Clutch
000
00000
000
000000
Driveline
00000
Electricafsystem (chassis)
00000
00000
Engine cooling
00000
Engine mechanical
00
00000
000
0000
000
Exhaust system
00000
000000
Fuel system
00000
000000
00000
000
Ignition system
000000
000000
00
Suspension
000000
00000
000000
Transmission (manual)
000000
00000
Transmission (automatic)
00000
00000
000000
000000
Trouble Index
00000
00000
0000
Cost Index
00000


## стр. 168

DATADENSITYANDSMALLMULTIPLES
175
Conclusion
Well-designed small multiples are
: inevitably comparative
: deftly multivariate
• shrunken, high-density graphics
: usually based on a large data matrix
: drawn almost entirely with data-ink
• efficient in interpretation
: often narrative in content, showing shifts in the relationship
between variables as the index variable changes (thereby
revealing interaction or multiplicative effects).
Small multiples reflect much of the theory of data graphics:
6 The two aphorisms on the meaning of
"less"' are, respectively, credited to Lud-
For non-data-ink, less is more.
wig Mies van der Rohe and to Robert
Venturi, Complexity and Contradiction in
For data-ink, less is a bore.6
Architecture (New York, second edition,
1977), p. 17.


## стр. 169

Carte Figuralioe oco pateo ucsiveo en bomnes elanie qu Cuuilal conduisins' Copagne
Cigende.
Les moules louwes Kwtiniduilaldowprisonis
cu Dialie cw Niaversamles Ganles (oedon Lolghe.).
porlaforguePesgoned aolocies iraidon O'u millimelz
ODresie pae ON. Oninare, Suspedlue Giniral-ves ont sctChaustis widaike
Laric le2uovenlu18g.
Seltiberiens
GAULE
ESPAGNH
yon
Hergetes
Bargusiens
PsEspri
Turir
ian
Corle Hguralive es petls,pucsics m bommes sel'enie Chaugaise Qang la caupagne- oeRusie A812 ~1813.
lomSopaeoiliipimiiloopleia
MOSCO
Rasiclemoiccuaguiuydoit
es gonas.Leyrougedisigucdobommoqiveulienuren
LesAendrigusuent gui omSeoi ibroeclacake omkkpuisil
SagaemChiigrFeznaChabryijmseDaoacieelwpsesO
LofajililmulioelajappoilaopuDucullaDataiuaisi
aJoBilew u
AjomrsCohdaWudoksieuonjouomcbiavl'aic.
Polotak
CHoubakoe
00.000
Bolr
aint
TABLkAUCRAPHIOUE dela tenperatute en degresd therimomche deRcaurmur au dessous
zero.
Phsie 24 s.
Lu Cavay
eNibovyde
-20: 28 8
 30'e6 x


## стр. 170

Aesthetics and Technique in Data Graphical Design
Along with the amazing graphic of the French losses in the Russiar
invasion, Minard includes a second “Carte Figurative." It portrays
Hannibal's fading elephant campaign in Spain, Gaul, and Northern
Italy. Minard uses a light transparent color for flow-lines, allowing
Charles Joseph Minard, Tableaux Gra-
the underlying type to show through. This refined use of color to
phiques et Cartes Figuratives de M. Minard,
1845-1869, a portfolio of his work held
depict more information contrasts with the garish tones too often
by the Bibliotheque de I'Ecole Nationale
seen in modern graphics.
des Ponts et Chaussees, Paris.
What makes for such graphical elegance? What accounts for
the quality of Minard's graphics, of those of Playfair and Marey,
and of some recent work, such as the new view of the galaxies?
Good design has two key elements:
Graphical elegance is often found in simplicity
of design and complexity of data.
Visually attractive graphics also gather power from content and
interpretations beyond the immediate display of some numbers.
The best graphics are about the useful and important, about life
and death, about the universe. Beautiful graphics do not traffic
with the trivial.
On rare occasions graphical architecture combines with the data
content to yield a uniquely spectacular graphic. Such performances
can be described and admired but there are no easy compositional
principles on how to create that one wonderful graphic in millions.
As Barnett Newman once said, “Aesthetics is for the artist like
Ornithology is for the birds."
What can be suggested, though, are some guides for enhancing
the visual quality of routine, workaday designs. Attractive displays
of statistical information
. have a properly chosen format and design
: use words, numbers, and drawing together
• refect a balance, a proportion, a sense of relevant scale
• display an accessible complexity of detail
: often have a narrative quality, a story to tell about the data
: are drawn in a professional manner, with the technical details
of production done with care
: avoid content-free decoration, including chartjunk.


## стр. 171

178
THEORYOFDATAGRAPHICS
The Choice of Design: Sentences, Text-Tables, Tables,
Semi-Graphics, and Graphics
The substantive content, extensiveness of labels, and volume and
ordering of data all help determine the choice of method for the
display of quantitative materials. The basic structures for showing
data are the sentence, the table, and the graphic. Often two or
three of these devices should be combined.
The conventional sentence is a poor way to show more than
two numbers because it prevents comparisons within the data.
The linearly organized fow of words, folded over at arbitrary
points (decided not by content but by the happenstance of column
width), offers less than one effective dimension for organizing the
data. Instead of:
Nearly 53. percent of the type A
group did' something or other
compared to 46 percent of B and
slightly more than 57 percent ofC.
Arrange the type to facilitate comparisons, as in this text-table:
The three groups differed in how
they did something or other:
Group A 53%
Group B 46%
Group C 57%
There are nearly always better sequences than alphabetical--for
example, ordering by content or by data values:
Group B 46%
Group A 53%
Group C 57%
Tables are clearly the best way to show exact numerical values,
Department of Surveys, Ministry of
Labour, Atlas of Israel (Jerusalem,
although the entries can also be arranged in semi-graphical form.
1956-), vol. 8, p. 8.
Tables are preferable to graphics for many small data sets.1 A
table is nearly always better than a dumb pie chart; the only
worse design than a pie chart is several of them, for then the
viewer is asked to compare quantities located in spatial disarray
1On the design of tables, see A.S.C.
Ehrenberg,“Rudiments of Numeracy,"
both within and between pies, as in this heavily encoded example
Journal of the Royal Statistical Society,
from an atlas. Given their low data-density and failure to order
A, 140 (1977), 277-297.
numbers along a visual dimension, pie charts should never be used.2
2 This point is made decisively in Jacques
Bertin, Graphics and Graphic Information
Processing (Berlin, 1981). Bertin describes
multiple pie charts as “completely
useless" (p. 111).


## стр. 172

How Different Groups Voted for President
Based on 12,782 interviews with voters at their polling places. Shown is how each group divided
group.
CARTER-FORD
CARTER
REAGAN
ANDERSON
in 1976
Tables also work well when the data
66
26
Democrats (43%)
77 -22
12
30
54
Independents (23%)
presentation requires many localized
43-54
11
84
Republicans (28%)
9·90
57
27
11
Liberals (17%)
comparisons. In this 41o-number table that I
70- 26
84-
42
48
Moderates (46%)
51-48
23
71
Conservatives (28%)
designed for the New York Times to show how
29-70
70
14
13
Liberal Democrats (9%)
86-12
66
28
different people voted in presidential elections
64
Moderate Democrats (22%)
77-22
53
41
Conservative Democrats (8%)
64-35
72
19
Politically active Democrats (3%)
in the United States, comparisons between the
Democrats favoring Kennedy
24
66
in primaries (13%)
elections of 1980 and 1976 are read across each
29
15
Liberal Independents (4%)
50
64-29
31
53
13
Moderate Independents (12%)
line; within-election analysis is conducted by
45-53
69
22
Conservative Independents (7%)
26-72
66
9526
25
reading downward in the clusters of three to
Liberal Republicans (2%)
17-82
13
81
Moderate Republicans (11%)
11-88
65
91
Conservative Republicans (12%)
seven lines. The horizontal rules divide the data
86-9
Politically active Republicans (2%)
89
East (32%)
43
47
into topical paragraphs; the rows are ordered so
51-47
44
51
(%)
54-45
51
Midwest (20%)
41
as to tell an ordered story about the elections.
48-50
10
West (11%)
35
52
46-51
This type of elaborate table, a supertable, is likely
Blacks (10%)
378
82
14
82·16
54
36
Hispanics (2%)
75 - 24
36
55
Whites(88%)
to attract and intrigue readers through its
47 -52
46
Female (49%)
45
77
50 -48
Male (51%)
28
organized, sequential detail and reference-like
50 -48
Female, favors equal rights
54
32
amendment (22%)
quality. One supertable is far better than a
11
Female,opposes equal rights
29
66
amendment (15%)
hundred little bar charts.
Catholic (25%)
51
40
54-44
45
Jewish (5%)
14
64-34
64
37
Protestant (46%)
44-55
Born-again white Protestant (17%)
34
61
44
43
11
18-21 years old (6%)
48-50
43
43
11
22 - 29 years old (17%)
51-46
(%)ioea0
54
764-
37
49-49
45-59 years old (23%)
39
55
47-52
54
40
60 years or older (18%)
47-52
Family income
41
Less than $10.000 (13%)
50
58·40
47
42
$10,000 - $14,999 (14%)
55-43
38
53
$15,000 - $24,999 (30%)
48-50
32
58
$25,000-$50,000 (24%)
36-62
Over $50,000 (5%)
25
65
33
56
Professional or manager (40%)
41 -57
Clerical, sales or other
42
48
8537
white-collar (11%)
46·53
46
Blue-collar worker (17%)
47
57-41
29
Agricutture (3%)
66
55
35
Looking for work (3%)
65 -34
Education
46
48
High school or less (39%)
57- 43
Some college (28%)
55
35
51-49
51
35
11
College graduate (27%)
45-55
47
44
Labor union household (26%)
78
59-39
35
55
No member of household in union (62%)
43-55
Family finances
53
37
878
Better off than a year ago (16%)
30 - 70
46
46
Same (40%)
51-49
25
64
Worse off than a year ago (34%)
77 - 23
Famity finances and poitical party
Democrats,better off
16
thana yearago (7%)
69 - 31
Democrats,worse off
47
39
than a year ago (13%)
94-6
Independents, better off (3%)
45
36
12
21
65
Independents, worse off (9%)
11
54
18
77
Republicans, better off (4%)
3-97
89
Republicans, worse off (11%)
24-76
More important problem
40
51
79
Unemployment (39%)
75-25
30
60
Inflation (44%)
35- 65
Feel that U.S. should be more forceful in
dealing with Soviet Union even ifit would
64
increase the risk of war (54%)
56
32
Disagree (31%)
10
49
38
Favor equal rights amendment (46%)
26
68
Oppose equal rights amendment (35%)
When decided about choice
47
50
２８７
Knew all along (41%)
44- 55
30
60
During the primaries (13%)
57-42
New York Times, November 9, 198o, p. A-28.
36
55
During conventions (8%)
51-48
30
54
13
Since Labor Day (8%)
49-49
38
46
13
In week before election (23%)
49- 47
Source: 1976 and 1980 election day surveys by The New York Times/CBS News Poll and
1976 electlon day survey by NBC News.


## стр. 173

180
THEORYOFDATA GRAPHICS
For sets of highly labeled numbers, a wordy data graphic-
coming close to straight text-works well. This table of numbers
is nicely organized into a graphic:
Some Wnners and Losersin the Forecasting Game
Chase
Econometrics:
7.4%
Councll ofEconomic
Forecoeting:
Wharton Econometric
+4.7%
0.8%
Data
Abouta yearago,elghtforecasterswereaskedfor
+4.5%
Conference
Boerd:
Resourcos:
6.7%
thelrpredictionson somekeyeconomic ndicators.
Nat.Asoc.of Businees
Here'showthe forecastsstackupagalnstthe
Nat.Asaoc.Of Busineus
+4.5%
Economists:
Economlsts:
probable1978results (shown ln theblack panel).
6.7%
Wharton Econometrlc.
J.B.M.Economica
+4.5%
Forecasting:
Department:
0.6%
Congreselonal Budget
Data
Otfice:
+4.4%
Rosources:
8.5%
Conferenca
NaLAssoc.Of Buslnees
4.2%
Congretslonal Budget
Boerd:
Economista:
+6.2%
6.3%
I.B.M.Economica
1.B.M.Economcs
Wharton Econometric
Council of Economic
+4.1%
+5.9%
Department:
Department:
Forecasting:
+21%
6.3%
RealG.N.P.
Industrial Production
Change in Consumer
Corporate Profits
Unempioyment
+3.8%
Prices:
Growth:
Growth:
+5.8%
+7.7%
Growth:
+13.3%
Rate:
6%
Conference
1.B.M.Economlce
Chese
Date
+5.5%
Econometrics:
+6.6%
+2.8%
Department:
Resources:
+10.5%
Data
NatAssoc.of Businees
+5.2%
L.B.M.Economics
Resources:
+6.5%
Economists:
Department:
+10.4%
WhartonEconometric
Conference
+6.2%
Chase
Forecosung:
+4.8%
Board:
Econometrics:
+6.5%
Chaee
Deta
conometrica:
+1.9%
Resources
+6.2%
Chase
Econometrics;+5.9%
Forocsstere arenot llsted
Councllof Economlc
In categorles forwhich thoy
+5.0%
did.notmakeapredictlon.
WhartonEconometric
Forecasting:
+5.4%
Aftortax
New York Times, January 2, 1979, p. D-3.
Making Complexity Accessible: Combining Words,
Numbers, and Pictures
Explanations that give access to the richness of the data make
graphics more attractive to the viewer. Words and pictures are
sometimes jurisdictional enemies, as artists feud with writers for
scarce space. An unfortunate legacy of these craft-union differences
is the artificial separation of words and pictures; a few style sheets
even forbid printing on graphics. What has gone wrong is that the
techniques of production instead of the information conveyed
have been given precedence.
Words and pictures belong together. Viewers need the help that
words can provide. Words on graphics are data-ink, making
effective use of the space freed up by erasing redundant and non-
data-ink. It is nearly always helpful to write little messages on the
plotting field to explain the data, to label outliers and interesting
data points, to write equations and sometimes tables on the graphic
itself, and to integrate the caption and legend into the design so
material and the graphic. (The size of type on and around graphics


## стр. 174

AESTHETICS AND TECHNIQUE 181
can be quite small, since the phrases and sentences are usually not
too long--and therefore the small type will not fatigue viewers
the way it does in lengthy texts.)
The principle of data /text integration is
Data graphics are paragraphs about data and
should be treated as such.
Words, graphics, and tables are different mechanisms with but a
single purpose-the presentation of information. Why should the
fow of information be broken up into different places on the page
because the information is packaged one way or another? Some-
times it may be useful to have multiple story-lines or multiple
levels of presentation, but that should be a deliberate design judg-
ment, not something decided by conventional production require-
ments. Imagine if graphics were replaced by paragraphs of words
and those paragraphs scattered over the pages out of sequence with
the rest of the text-that is how graphical and tabular information
is now treated in the layout of many published pages, particularly
in scientific journals and professional books.
Tables and graphics should be run into the text whenever pos-
sible, avoiding the clumsy and diverting segregation of "See Fig.
2,' (figures all too often located on the back of the adjacent page).3
3 "Fig.," often used to refer to graphics,
If a display is discussed in various parts of the text, it might well
is an ugly abbreviation and is not worth
the two spaces saved.
be printed afresh near each reference to it, perhaps in reduced
size in later showings. The principle of text/graphic/table inte-
gration also suggests that the same typeface be used for text and
graphic and, further, that ruled lines separating different types of
information be avoided. Albert Biderman notes that illustrations
were once well-integrated with text in scientific manuscripts, such
as those of Newton and Leonardo da Vinci, but that statistical
graphics became segregated from text and table as printing tech-
nology developed:
The evolution of graphic methods as an element of the scientific
enterprise has been handicapped by their adjunctive, segre-
gated, and marginal position. The exigencies of typography
that moved graphics to a segregated position in the printed
work have in the past contributed to their intellectual segre-
organizational segregation, with decisions on graphics often
passing out of the hands of the original analyst and communi-
cator into those of graphic specialists--the commercial artists
and designers of graphic departments and audio-visual aids
4 Albert D. Biderman, “The Graph as a
shops, for example, whose predilections and skills are usually
Victim of Adverse Discrimination and
more those of cosmeticians and merchandisers than of scientific
Segregation," Information Design Journal,
analysts and communicators.4
1 (1980), 238.


## стр. 175

182
THEORYOF DATA GRAPHICS
Page after page of Leonardo's manuscripts have a gentle but
Leonardo da Vinci, Treatise on Painting
thorough integration of text and figure, a quality rarely seen in
[Codex Urbinas Latinus 127o], vol. 2,
facsimile (Princeton,19s6),p.234,
modern work:
paragraph 827.
:234
chevai le cosc utdutt cfexc rminro minire chr noche
le mcnbva ma il tutto guast tipaya imbossibile apo-
trr figuvare Come sclfocchio fussc. o, e'la busa din
guavo gi byacio cguak ala tua tauoha dipinty
sia,a,bidhiosta m
dal ochio mito
Gyacio aflova tu
uedrai per csfo sha
cio tutte le cose dhe
mder sipotgfi din -
tvo dla lunghrta
dins onironte dh
Ccnto miglia in tuna confusa diminuttone che no
che fijuray diguele atana pavt c'habbiafiutya
ma apena potrug pove si picolo punio dhi penllo che
 aiogauubsp,unsh uboy? iouhhuu viy uo!
diia' migaa d'dishantid.
Perche G'mdmt'tin langha dintantay
st'dhmostramo pin scut nadlacima
che media basa .
 aria c'angyistn gradidi gross Ka in ogm gradode
C'mt de monti chr piu s'n adlzam pint msstyana la.
Sua natu.
rale oscu-
rita'pey
che mico
Sono impe-
cAvossc ia
e lvia!
che ndly
loro basa o'nella tucainta'che nclla remottione, Pro.
Uay,o, p,d,s.i, N. a.k, sano gradi dlawia chrem-
r sasotiglian'gudnu pin s'inakano , a,f, f h, h,k.
soro Galini grad twanuisah doxc lariaagista.
Finally, a caveat: the use of words and pictures together requires
a special sensitivity to the purpose of the design--in particular,
whether the graphic is primarily for communication and illus-
tration of a settled finding or, in contrast, for the exploration of
a data set. Words on and around graphics are highly effective-
5Experiments in visual perception indi-
sometimes all too effective--in telling viewers how to allocate
cate that word instructions substantially
determine eye movements in viewing
their attention to the various parts of the data display.5 Thus, for
pictures. See John D. Gould, “Looking
graphics in exploratory data analysis, words should tell the viewer
at Pictures," in Richard A. Monty and
John W. Senders, eds., Eye Movements
how to read the design (if it is a technically complex arrangement)
and Psychological Processes (Hillsdale, NJ.,
and not what to read in terms of content.
1976), 323-343.


## стр. 176

AESTHETICS AND TECHNIQUE 183
Accessible Complexity: The Friendly Data Graphic
An occasional data graphic displays such care in design that it is
particularly accessible and open to the eye, as if the designer had
the viewer in mind at every turn while constructing the graphic.
This is the friendly data graphic.
There are many specific differences between friendly and
unfriendly graphics:
Friendly
Unfriendly
words are spelled out, mysterious and
abbreviations abound, requiring the
elaborate encoding avoided
viewer to sort through text to
decode abbreviations
words run from left to right, the
words run vertically, particularly along
usual direction for reading occidental
the Y-axis; words run in several
languages
different directions
little messages help explain data
graphic is cryptic, requires repeated
references to scattered text
elaborately cncoded shadings, cross-
obscure codings require going back
hatching, and colors are avoided;
and forth between legend and graphic
instead, labels are placed on the graphic
itself; no legend is required
graphic attracts viewer, provokes
graphic is repellent, flled with
curiosity
chartjunk
colors, if used, are chosen so that the
design insensitive to color-deficient
color-deficient and color-blind (5 to
viewers; red and green used for
10 percent of viewers) can make sense
essential contrasts
of the graphic (blue can be distin-
guished from other colors by most
color-deficient people)
type is clear, precise, modest; lettering
type is clotted, overbearing
may be done by hand
type is upper-and-lower case, with
type is all capitals, sans serif
serifs
With regard to.typography, Josef Albers writes:
The concept that the simpler the form of a letter the simpler
its reading" was an obsession of beginning.constructivism. It
became something like a dogma, and is still followed by
“"modernistic"' typographers....Ophthalmology has disclosed
that the more the letters are differentiated from each other, the
easier is the reading. Without going into comparisons and
details, it should be realized that words consisting of only
capital letters present the most dificult reading-because of
their equal height, equal volume, and, with most, their equal
width. When comparing serif letters with sans-serif, the latter
provide an uneasy reading. The fashionable preference for
sans-serif in text shows neither historical nor practical
6Josef Albers, Interaction of Color (New
competence.6
Haven, 1963, revised edition 197$), p. 4.


## стр. 177

184
THEORYOFDATAGRAPHICS
Proportion and Scale: Line Weight and Lettering
Karlheinz Stockhausen,Texte, vol.2
(Cologne, 1964), p. 82, from the score
Graphical elements look better together when their relative pro-
of "Zyklus fur einen Schlagzeuger."
portions are in balance. An integrated quality, an appropriate
visual linkage between the various elements, results. This musical
score of Karlheinz Stockhausen exhibits such a visual balance:
Mischungen
In contrast, this next design is heavy handed, with nearly every
element out of balance: the clotted ink, the poor style of lettering,
the puffed-up display of a small data set, the coarse texture of the
entire graphic, and the mismatch between drawing and sur-
rounding text.:
70 %
60%
DEMOCRAT1C
SHARE OF
Actual result:
SEATS
Democrats received
50.9 % votes,
55.4 % seats
50%
(50% votes, 50% seats)
40%
Edward R. Tufte, “The Relationship
40%
50%
60%
Between Seats and Votes in Two-Party
DEMOCRATICSHAREOFVOTE
Systems,"American Political Science
Figure 4. Seats and Votes in 1968.
Review, 67 (June 1973), $51.


## стр. 178

AESTHETICS AND TECHNIQUE 185
Lines in data graphics should be thin. One reason eighteenth-
and nineteenth-century graphics look so good is that they were
engraved on copper plates, with a characteristic hair-thin line.
The drafting pens of twentieth-century mechanical drawing
thickened linework, making it clumsy and unattractive.
An effective aesthetic device is the orthogonal intersection of
lines of different weights:
Poster for the exhibition “"Mondrian and
Neo-Plasticism in America, Yale Uni-
versity Art Gallery, October 18 to
December 2, 1979. The original painting
was done in 1941 by Diller; see Nancy
J.Troy, Mondrian and Neo-Plasticism in
America (New Haven, 1979), p. 28.
Nearly every intersection of the lines in this design (based on a
painting by Burgoyne Diller) involves lines of differing weights,
and it makes a difference, for the painting's character is diluted
with lines of constant width:


## стр. 179

186
THEORYOFDATAGRAPHICS
Likewise, data graphics can be enhanced by the perpendicular
intersections of lines of differing weights. The heavier line should
be a data measure. In a time-series, for example:
The contrast in line weight represents contrast in meaning. The
greater meaning is given to the greater line weight; thus the data
line should receive greater weight than the connecting verticals.
The logic here is a restatement, in different language, of the
principle of data-ink maximization.
Proportion and Scale: The Shape of Graphics
Graphics should tend toward the horizontal, greater in length
than height:
lesser height
greater length
Several lines of reasoning favor horizontal over vertical displays.
First, analogy to the horizon. Our eye is naturally practiced in
detecting deviations from the horizon, and graphic design should
take advantage of this fact. Horizontally stretched time-series
are more accessible to the eye:


## стр. 180

AESTHETICS AND TECHNIQUE 187
The analogy to the horizon also suggests that a shaded, high con-
trast display might occasionally be better than the foating snake.
The shading should be calm, without moiré effects.
Second, ease of labeling. It is easier to write and to read words
that read from left to right on a horizontally stretched plotting-
field:
some
labels
some labels
instead of
some other labels
some
other
labels
Third, emphasis on causal influence. Many graphics plot, in essence,
effect
cause
and a longer horizontal helps to elaborate the workings of the
causal variable in more detail.


## стр. 181

188
THEORYOFDATAGRAPHICS
Fourth, Tukey's counsel.
7John W.Tukey,ExploratoryData
Analysis (Reading, Mass., 1977), P.129.
Most diagnostic plots involve either a more or less definite
dependence that bobbles around a lot, or a point spatter. Such
plots are rather more often better made wider than tall. Wider-
than-tall shapes usually make it easier for the eye to follow
from left to right.
Perhaps the most general guidance we can offer is that
smoothly-changing curves can stand being taller than wide,
but a wiggly curve needs to be wider than tall. . . .7
And, finally, Playfair's example. Of the 89 graphics in six dif-
ferent books by William Playfair, most (92 percent) are wider than
tall. Several of the exceptions are his skyrocketing government
debt displays. This plot shows the dimensions of each of those
89 graphics:
Graphic is taller than wide
Graphic is wider than tall
Height (inches)
Graphic is square
12
Each plotted point represents the
upper right-hand corner of one of
Playfair's graphics; for example
16
12
Length (inches)


## стр. 182

AESTHETICS AND TECHNIQUE 189
If graphics should tend toward the horizontal rather than the ver-
8 The combination of geometry and
tical, then how much so? A venerable (fifth-century B.c.) but
mysticism surrounding the Golden Rec-
tangle can be seen in Miloutine Boris-
dubious rule of aesthetic proportion is the Golden Section, a "di-
savlievitch,TheGoldenNumberandthe
Scientific Aesthetics of Architecture (New
York, 1958) and Tons Brunes, The Se-
is to the greater part as the greater is to the whole:
crets of Ancient Geometry (Copenhagen,
1967),vols.1 and 2.
a＋b
1.618..
In turn the Golden Rectangle is
1.0
1.618..
The nice geometry of the Golden Rectangle is not unique;
Birkhoff points out that at least five other rectangles (including
the square) have one simple mathematical property or another for
9 George D. Birkhoff, Aesthetic Measure
which aesthetic claims might be made:9
(Cambridge, 1933), pp. 27-30.
= 1.414
7=1.618
=1.732
Playfair favored proportions between 1.4 and 1.8 in about two-
thirds of his published graphics, with most of the exceptions
Golden Rectangle
moving more toward the horizontal than the golden prescription:


## стр. 183

190
THEORYOFDATAGRAPHICS
Visual preferences for rectangular proportions have been studied
by psychologists since 186o, but, even given the implausible as-
 sumption that such studies are relevant to graphic design, the find-
ings are hardly decisive. A mild preference for proportions near
to the Golden Rectangle is found among those taking part in the
experiments, but the preferred height/length ratios also vary a
great deal, ranging between
1.0
and
1.0
1.2
2.2
And, as is nearly always the case in experiments in graphical
perception, viewer responses were found to be highly context-
dependent.10
10I have relied on Leonard Zusne, Visual
Perception of Form (New York, 1970),
ch.1o, for a summary of the immense
The conclusions:
literature.
. If the nature of the data suggests the shape of the graphic,
follow that suggestion.
: Otherwise, move toward horizontal graphics about so percent
wider than tall:


## стр. 184

Epilogue: Designs for the Display of Information
Design is choice. The theory of the visual display of quantitative
information consists of principles that generate design options and
that guide choices among options. The principles should not be
applied rigidly or in a peevish spirit; they are not logically or mathe-
matically certain; and it is better to violate any principle than to
place graceless or inelegant marks on paper. Most principles of
design should be greeted with some skepticism, for word authority
can dominate our vision, and we may come to see only through
the lenses of word authority rather than with our own eyes.
What is to be sought in designs for the display of information
is the clear portrayal of complexity. Not the complication of the
simple; rather the task of the designer is to give visual access to
the subtle and the difficult-that is,
the revelation of the complex.


## стр. 185

Index


## стр. 186

194
INDEX
Boutique Data Graphics  118
aesthetics, graphical
177-191
constant dollars 6s-68
Bowen, William G. 9s
air pollution 42, 170
Consumer Reports  80, 174
Akahata ("Red Flag")
83
box plot 97, 123, 129
context74-75
Albers, Josef  183
Brier, Stephen S. 14
Converse, Philip E. 147
Alder, Berni 134, 145
Brinton, Willard C.112
copper, conductivity of 49
Brown, Denise Scott 116-117
AmericanEducation118
Cornford, Eain M. 109
American Political Science Review 167
Brunes, Tons 189
Cosmographia  22
Annuaire Statistique de la France 167
Bryan, Kirk 99
county maps 16-20, 153
Anscombe, F.J. 14
Business Week 63, 83, 167
Cox, Michael D. 99
Anscombe's quartet 13-14
Crotty, William J. 9s
area and quantity 69-73
Curti, Merle 85
Arkin, Herbert 112
calculus 9
Asahi83, 167, 168
calculus, graphical 46
Dahl, Robert A.
85
California Water Atlas 119
Asch, S. E. 56
Dakin, Edwin F.
¥15
astronomical graphics  26-29, 154, 166
Campbell, Angus 147
Daniel, Cuthbert
133
Ayres, Leonard P. 141, 155
Campbell, Donald T. 75
data-based grid 148
Ayres, Richard E. 95
cancer16-20,47,171
data-based labels  149-152
cancermaps16-20,121
data-built data-measures
139-144
Cappon, Lester J.146
data density161-169
cars, frequency of repair 174
Bamburger, Clara Francis 82
data-ink 91-105
Bancroft, T. A. 53, 140
Cartesian coordinates9
data-ink maximization 96-105,
bar chart 96-97, 126-128, 129
cause and effect 37, 47, 82, 187
123-137, 175, 186, 187
Barabba, Vincent P. 153
CEM 56
data-ink ratio 93-96
Barnett, Vic 114, 168
chartjunk .107-121
data maps 16-27
before-after time-series 39
Chavannes, E. 21
data matrix167-169
chemical elements 102-105
Beniger, James R. 20, 86
data measures 139-144
Bertin, Jacques 112, 166, 169, 178
Chernoff faces 97, 142
data/text integration18o-182
Bickmore, D. P. 162
Chernoff, Herman 136, 142
data variation60-61
Biderman, Albert D. 181
Cheysson, E. 154
Davis, John C. 162
Big Duck'116, 117
chicken, 4,340-pound
73
Day Mines, Inc. 54
bilateral symmetry 97
cholera map 24
decoder, visual 153-154
Biochemistry 110
chromosomes172-173
deflating money
6s-68
Biochimica et Biophysica Acta
Cleveland, William S.38,168
110
Der Spiegel  83
Birkhoff, George D. 189
color153-154, 183
design variation
60-63
blot maps20, 139
color-deficient viewers183
Dewey, Edward R. 15
Blot, William J. 16
Colton, Raymond R.112
Die Zeit  83
Bonner, John Tyler 94
computer graphics 26-27, 29, 42, 112,
Diller, Burgoyne185
boring statistics79-8o, 87
116, 120-121, 136, 153, 170
distortion, graphical 55-59
189
Connecticut speeding 74-75
Borissavlievitch, Miloutine
dogs so


## стр. 187

INDEX
195
Doll, R.47, 82
gray shades 154
Kolers, Paul A. 79
dollars, constant 6s-68
grids  112-116
Kooi, Kenneth 93
dot-dash-plot133, 136, 139, 152
grids, data-based 145-148
Kouchoukos, Nicholas109
double-functioning labels 149-152
grids, gray 116
Kuznicki, James T. 100, 109
Duchamp,Marcel 36
grids, white127-129, 136
ducks 116-121
Groth, EdwardJ.26
labels on graphics180-182, 183, 187
Gurnett, Donald A. 29
Lambert, Johann Heinrich 29, 32,
“Easter Wings"
143
45-46
half-face 97, 136
economic data 15, 32-34, 38, 54-55,
Lancet 110
Halley, Edmond 23
61-68, 70, 91-92, 108, 126, 148, 152,
lane stripes 144
Hankins, Timothy H. 134
158, 161, 180
Larsen, Wayne A. 129
Hannibal's campaign 176-177
The Economist 63,83,167
Lauer, A. R. 144
educational tests, graphics 86
Hayward, Roger 102, 136
Law School Admission Test,
Ehrenberg,A.S.C.178
Herbert, George 143
graphics 86
election graphics 147, 179
Herdeg, Walter 80, 152
Learning from Las Vegas 116-117
electroencephalogram 93
herring catches  172
Leonardo da Vinci181-182
elegance, graphical 177
hierarchy in graphics  153-159
less is a bore 175
Eliot, T. S. 100
high-information graphics 168-169
less is more 175
Hilgard, Ermest 85
encodings178,183
lettering 184
histogram 126-128
erasing principles 96-100, 136
Lie Factor57
histogram, living 140
Erbring,Lutz120
lies, defense of 76-77
Hjort, Johan 172
excellence, graphical 13-51
Liley, P. E. 49, 15o
Ho, C. Y. 49, 150
line weight 185
Hoover, Robert 16
living histogram 140
Fienberg, Stephen E. 14
horizon, analogy to 186-187
Long, John Hamilton 146
horse paces34-35
"Fig.181
Los Angeles smog  42, 170
Finkner, Alva L. 153
House of Representatives  37
Los Angeles Times 42, 69
Huot, Marie E. 109
Fiorina, Morris 66
lung cancer 16-20, 47
Fisher, R. A. 133
lying graphics76-77
Flanigan, William H. 8s
identification numbers
149-150
Flury, Bernhard 97
Israel, Atlas of 178
Macdonald-Ross, Michael  56
Fortune 167
Italian post office72
MacGregor, A. J.112
Francolini, C. M. 153
Izenour, Steven 117
magnetic monopole 39
Frankfurter Allgemeine 83
mail, House of Representatives  37
Japan, graphics in university entrance
Fraumeni, Joseph F.16
Malcolm, Andrew H. 84
French communes166
exams86
Manvel, Allen D. 81
Japanese beetle  43, 121
French wine map 25-26
map, blot  20, 139
friendly data graphics  183
Japanese graphics  82-84
map, cancer 16-20
fuel economy graphic
JASA style sheet 110, 150-151, 164
57-59
map, cholera 24
Funkhouser, H. Gray 20, 28, 154
Joiner, Brian L. 140
map, data16-27
Journal of the American Chemical
map, French wine 25-26
Gabaglio, Antonio 72
Society 110
map, galaxies26-27, 154, 166
galaxies map 26-27, 154, 166
Journal of American Medical Association
map, Israel 178
gecko 36
167
map, patch 20
Geological Survey maps  168
Journal of the American Statistical
map, thematic 16-27
Gilbert, E. W. 24
Association 110, 150-151, 164,
map, Yi Chi Thu 20-21
Goldenberg, Edie N.
167-168
120
Marey, E.J. 31, 34-36, 40, 115-116, 121
Goodin, W.R. 170
Journal of Biological Chemistry 110
Mason, Thomas J. 16
Gould, John D.182
Journal of Chemical Physics110
Masterton, William 85
Journal of the Royal Statistical Society167
government spending
64-68, 158
Matisse, Henri 160
grade school graphics  86
Jupiter graphic 29
maximizing data-density 168
68
Graph of Magical Parallelepipeds
maximizing data-ink 96-105, 123-137,
Graphical Hack  59
Kahrl, William L. 119
175, 186, 187
Kelley, Stanley 95
gray grid 116
McClenaghan, William


## стр. 188

196
INDEX
parallel schematic plot  125
McCracken, Paul 48
Satet, R. 69, 112
McCullagh, Michael J.162
patch maps 20
Sato, Isao 82, 85
Pauling, Linus 85, 102
McCutcheon, N.Bruce100, 109
Scarf, F. L. 29
McGill, Robert129
Pearson, Karl 145
scatterplot 130-135
McKay, Frank W. 16
Peebles, P.James E. 26
Schlee, Susan 172
McRae, Gregory J. 42, 170
periodicity of elements  102-105
Schmid, Calvin F. 112
Meihoefer, H.J. 56
perpendicular lines 185-186
Schmid, Stanton E.112
melanoma 171
Petchenik, Barbara Bartz 146
Science39, 83, 109, 110, 167, 173
Mies van der Rohe, Ludwig
Phillips curve 48
Science Indicators, 1974
175
60
Miller, Arthur H. 120
pie chart 178
Scientific American 50, 73, 167
Miller, Warren E. 147
Pittsburgh Civic Commission 5s
sea-horse 36
Minard, Charles Joseph  24-25, 39,
Playfair, William 9, 32-34, 43-45, 52,
Seinfeld, J. H. 170
64-65, 73, 91-92, 126, 148, 188-189
40-41, 51, 121, 176-177
Seldner, Michael 26
Mitchell, H. L. so
population density map 155-157
semi-graphics178-180
moire vibration 107-112
Potter, D. E. 145
Senders, John W.168, 182
Le Monde 83, 167
Powell, R. W. 49, 150
Shahn, Ben 177
Mondrian, Piet 185
Prakash, Om 172
shape, graphical  186-190
Monkhouse, F.J.112, 16s
Pravda83,167
Shinohara, Miyohei 82, 8s
Monty,Richard A.168, 182
Pravda School of Ordinal Graphics 76
Shiskin, Julius 38
Moore, Carol 152
presidential vote graphics 147, 179
Shrink Principle 169
Moscow, Napoleon's campaign 40-41
press, graphical sophistication  82-84
Shryock, Henry S. 113
121, 176-177
Proceedings of the National Academy of
Siebers, B. H. 26
mountain-to-the-sea  154
Sciences, U.S.A. 110
Siegel, Jacob S.113
Psychological Bulletin  167
multifunctioning elements
139-159
Silverstein, Louis 80
multiple viewing angles 154-155
psychological experiments  ss-s6
Slowinski, Emil 85
multiple viewing depths  154-155
Pugin 117
small multiple 42, 48, 170-175
multiwindow plots  114, 171
puzzle graphics 153
smog42,170
Murphy, Edmond A. 172
Snow, Dr. John 24
Museum of Modern Art 91
quartile plot 124, 136, 139
Social Indicators, 1973163
Napoleon's march40-41, 51, 121,
sophistication, graphical 82-86
range-frame130, 136, 139, 149, 152
Spear, Mary Eleanor 81, 112, 123
176-177
redundant data-ink96-100
narrative graphics  40-43
starfish36
Reinhardt, Ad 122
Statistical Abstract of the United States
National Science Foundation
60
Reiss, Albert J.14
Nature110, 167
161, 167
relational graphics  43-50
stem-and-leaf plot  140
Needham, Joseph  20
Rhone bridge 39
Stockhausen, Karlheinz
New England Journal of Medicine
184
110,
Rickett, Barney J. 134
167
stock prices 15
Riedwyl, Hans 97
Stokes, Donald E. 147
Newman, Barnett177
Riley, Bridget , 108
Newman, L. Hugh 43
strangers142
road stripes 144
Newsweek 167
Strunk, William 81
Roberts, K. V. 145
Sunday Times (London)
63
Newton, Isaac 181
Robinson, Arthur H. 20, 40
sunshine, British 165
New York City weather 30, 121, 164
Robyn, Dorothy L. 20
supertable 179
New York Times 30, 54, 57, 61, 66, 71,
Rogers, Anna C. 112
Swift, Jonathan 106
76, 80-83, 86, 121, 164, 167, 179, 180
Ross, H. Laurence 75
Sypher, Wylie 139
Nihon Keizai  83
royalty, genealogy 34-35
non-data-ink 96, 107
rugplot 135, 136
table-graphic  145, 158-159
Nude Descending a Staircase  36
Ruskin, John 117
tables 56, 178-180
ocean currents 99
Tanur, Judith 8s
oil prices 61-63
sampling error 172
television graphics  76, 81
optical art  107-108
Sampson, Roy J.85
Tell-A-Graf 112
optical dots  114
Samuelson, Paul  85
Terpenning, Irma J. 38
orthogonal lines  185-186
sans serif 183
textbooks 84-8s
outliers 142
SAS/GRAPH 112
textbooks, statistical graphics  112


## стр. 189

INDEX
197
Tukey, Paul A. 114, 168
text-tables  178-180
Wilk, Martin B. 53
Thissen, David 142
tungsten, conductivity of 1so
Wilkinson, H. R. 112, 16s
Thomas, Edward Llewellyn 168
typography 178-183
Wilson, James Q.8s
Thomas, LaVerne 85
Wiskenmann, Arthur
171
Thompson, Morris M. 168
World War I graphic
Valery, Paul 153
141
Thrower, Norman J. W. 23
Wurman, Richard Saul
Vasarely, Victor 108
90
Thurber, James 52
Vauthier, L. L. 154
tick marks127-129,149
Yajima, Yokichi 85
Venturi, Robert 117, 139, 175
Tilling, Laura 32, 45-46
Youden, W.J. 143
viewing architecture 159
Time62, 71, 79, 83
Yi Chi Thu map20-21
The Times (London) 83, 167
Yunis, Jorge J.172
time-series  28-39
Wainer, Howard 79, 142, 153
time-series, before-after 39
Waldrop, M. Mitchell 39
Zeeman, E. C. so
Todd, Lewis Paul  85
Wall Street Journal  83, 167-168
Zingale, Nancy H. 85
train schedule 31, 98, 115-116, 121
Washington Post62, 70, 83
Zusne, Leonard 97, 190
Troy, Nancy J. 18s
White, E. B. 81
Tufte, Edward R. 29, 53, 75, 95, 184
white grid 127-129, 136
Tukey, John W. 53, 114, 123, 125,
White, Jan 79-80
129, 136, 140, 168, 188
white pines so
The following illustrations are reprinted by permission:
Wesley Publishing Company. Registration rates @ 197o Holt,
CHAPTER 1.Anscombe's quartet @ 1973 American Statistical Asso-
Rinehart and Winston. Ocean curents, Kirk Bryan, Princeton
ciation. Map of the galaxies, P. James E. Peebles, Princeton Uni-
University and the American Meteorological Society. Bar chart,
versity. Radio emissions of Jupiter, Donald A. Gurnett, @ 1979
taste experiment, James T. Kuznicki, Proctor & Gamble Company.
American Association for the Advancement of Science.New York
Roger Hayward drawing of periodic properties of elements, Linus
City weather history @ 1981 The New York Times Company.
Pauling. CHAPTER s. Vertical bars, glucose transfer, Eain M.
Text on franked mail @ 197s The New York Times Company.
Cornford, @ 1981 American Association for the Advancement of
Magnetic monopole @ 1982 American Association for the Advance-
Science. Multiwindow plot, Paul A. Tukey. Big Duck, Peter Blake.
ment of Science. Bridge on Rhone, Bibliotheque de I'Ecole
California crops, State of California, Office of Planning and Research.
Nationale des Ponts et Chaussees. Los Angeles smog, by Bob Allen
Newspaper content  1979 American Political Science Association.
@ 1979 The Los Angeles Times, based on data from Gregory J.
CHAPTER 6. Parallel schematic plot @ 1977 Addison-Wesley Pub-
McCrae, California Institute of Technology. Japanese beetle @ 196s
lishing Company. Box plot variation @ 1978 American Statistical
Aldus Books, London. Phillips curve, Organisation for Economic
Association. Pulsar signals @ 197s Academic Press.Empirical cumu-
Cooperation and Development, Paris. Dogs @ 1976 Scientific
lative distribution @ 1976John Wiley. CHAPTER 7. Stem-and-leaf
American, Inc. CHAPTER 2. Payments to travel agents @ 1978
plot @ 1972 The Iowa State University Press, Living histogram,
The New York Times Company. Drawing by CEM @ 1961 The
Brian Joiner. Magnetohydrodynamics @ 1970 Academic Press. 1783
New Yorker Magazine, Inc. Fuel economy standards @ 1978 The
map @ 1976 Princeton University Press. 1956 and 1960 elections @
New York Times Company. oPEc oil prices @ 1978 The New
1966 John Wiley. CHAPTER 8. French communes @ 1973 Mouton
York Times Company. Oil prices @ 1979 Time, Inc. Oil prices @
and Gauthier-Villars.Bertin small multiple @1973 Mouton and
1979 The Washington Post. Real price of oil, Business Week, @
Gauthier-Villars. Melanoma @ 1972 Springer-Verlag. Normal dis-
1979 McGraw-Hill, Inc. Real price of oil @ 1979 The Sunday
tributions 1964 Pergamon Press, Ltd, Chromosomes, Jorge J.
Times, London.Real price of oil @1979TheEconomist.Growth
Yunis, @ 1982 American Association for the Advancement of
of government @ 1977 Yale University Press. New York budget
Science. Automobile frequency of repair @ 1982 Consumers Union
@ 1976 The New York Times Company.Shrinking doctor, by
of the United States, Inc.CHAPTER 9.How different groups
Bob Allen and Pete Bentevoja, @ 1979 The Los Angeles Times.
voted for president @198o The NewYork Times Company.Fore-
Shrinking dollar @ 1978 The Washington Post. Picture of oil der-
casting  1979 The New York Times Company. Leonardo da Vinci
ricks @ 1981 The New York Times Company. CHAPTER 3. Views
drawing, facsimile @ 19s6 Princeton University Press. Musical
on economy @ 198o The New York Times Company. Pace of city
score, Karlheinz Stockhausen,@ 1964 Verlag M.DuMont Schauberg.
life @ 1976 The New York Times Company. CHAPTER 4. Elec-
Seats-votes graph @ 1973 American Political Science Association.
troencephalogram @ 1971 Harper & Row. Generation time @ 196s
Poster illustration based on Burgoyne Diller, Geometrical Composi-
Princeton University Press. Registration rates @ 1967 American
tion in Black, Red, and White, Yale University Art Gallery,
Political Science Association. Registration rates @ 1970 Addison-
Collection Sociéte Anonyme.


## стр. 190

Acknowledgments, Second Edition
In preparing this new edition, I am grateful to Michael Arsenault,
Michael and Winifred Bixler, Nicholas Cox, Inge Druckrey,
Howard Gralla, Graham Larkin, MaryBeth Uryga, Carolyn Williams,
and to GHP
The wonderful staff of Graphics Press continues with their very
special care: Kate Atkinson, Karen Bass, Cynthia Bill, Donna Karosi,
Elaine Morse, Kathy Orlando, Peter Taylor, and Carolyn Williams.
January2001
Cheshire, Connecticut


## стр. 191

Acknowledgments
I am indebted to many for their advice and assistance with this book.
For leave and research support during several academic years,
the Center for Advanced Study in the Behavioral Sciences, the
John Simon Guggenheim Foundation, the Woodrow Wilson School
of Princeton University, and Yale University.
For providing access to their superb collections, the Bibliotheque
Nationale and the Bibliotheque de I'Ecole Nationale des Ponts et
Chaussées in Paris, and, at Yale University, the Historical Medical
Library and the Beinecke Rare Book and Manuscript Library.
of statistical graphics, several members of the art department at the
New York Times and my students in Graphic Design and in the
Department of Statistics at Yale.
For assistance in establishing Graphics Press, Peter B. Cooper,
Earle E. Jacobs, Jr., and Trudy Putsche.
For design and artwork, Howard I. Gralla and Minoru Niijima.
For their help and hospitality in Paris during my work on the
Minard drawings, Michel Balinski, Jean Dubout, André Jammes,
and Claudine Kleb.
For providing examples and for suggesting improvements in the
manuscript, James Beniger, Inge Druckrey, Timothy Gregoire,
Joanna Hitchcock, Joseph LaPalombara, Kathryn Scholle, Stephen
Stigler, Howard Wainer, and Ellen Woodbury.
For their reviews of the manuscript and for their inspiration and
encouragement through all the years of this enterprise, Frederick
Mosteller and John W. Tukey.
June 1982
Cheshire, Connecticut

