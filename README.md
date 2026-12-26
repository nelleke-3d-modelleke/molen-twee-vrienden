# Molen De Twee Vrienden, Bergen op Zoom – FreeCAD-model

<a href="https://nelleke-3d-modelleke.github.io/molen-twee-vrienden/"><img src="https://raw.githubusercontent.com/nelleke-3d-modelleke/.github/main/profile/beeld/logo.png" align="right" width="130" alt="Nelleke 3D Modelleke"></a>

**[Vlieg rond dit model in je browser](https://nelleke-3d-modelleke.github.io/molen-twee-vrienden/)**

![molen-twee-vrienden](renders/geheel.png)

Ronde stenen beltmolen uit 1890 in Borgvliet, Oude Huijbergsebaan 227. Korenmolen, gerestaureerd tussen 1979 en 1982, vlucht 25,50 m. Rijksmonument 9225. Alleen de buitenkant.

- `model/DeTweeVrienden.FCStd` – mm, x = oost, y = noord, z = 0 = erf voor de poort (NAP + 13,1 m), oorsprong = hart van de romp.
- `scripts/`: `bouw.sh`, `inkleuren.py`, `renders.sh`. Bovenin `bouw_molen.py` staan `AZK` (richting van de kap) en `HOEK` (stand van de wieken).

## Bronnen
- [Molendatabase 563](https://www.molendatabase.nl/nederland/molen.php?nummer=563) (vlucht, roeden, as), [molendetweevrienden.nl](https://molendetweevrienden.nl/geschiedenis-van-molen-de-twee-vrienden), [Monumentenregister 9225](https://monumentenregister.cultureelerfgoed.nl/monumenten/9225)
- Foto's op Wikimedia Commons: Rijksdienst voor het Cultureel Erfgoed (1962-1982, CC BY-SA 4.0) en een kleurenfoto uit 2009, zie `referentie/commons.json`
- PDOK: laserhoogte (AHN), BAG en luchtfoto's 2021 en 2024

## Maten
- Voet van de romp uit de BAG (straal 3,73 m), belt rechtstreeks uit de laserhoogte (4,2 m hoog), hoogte van de kap uit de laserhoogte.
- Hoogte van de romp, vensters, kap, spruiten, staart en poort uit foto's, ca. ± 0,1 tot 0,2 m.

## Aangenomen
- Noord- en westkant van de romp (geen foto's, dus zonder vensters getekend), kleuren van het beschot aan de voorkant, stand van kap, wieken en zeilen, inrichting van het erf. Het molenhuisje staat niet in het model.
- Begroeiing: de struiken staan waar de laserhoogte begroeiing meet, vorm en soort zijn bedacht. Haag, hekpaal, paaltjeshek en molensteen-bloembak komen van de kleurenfoto uit 2009, plaats op ongeveer 0,5 m. Het middenschot aan de voorkant van de kap komt van een foto uit 1981.
- Kleurverloop en vlekken in het metselwerk, naden, plooien en touwen van de zeilen, en het beslag op roeden, spruiten en staartbalk zijn naar gangbaar molenwerk getekend, niet steen voor steen of bout voor bout opgemeten.


## Licentie
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.nl): vrij te gebruiken en aan te passen met naamsvermelding (*nelleke-3d-modelleke*), niet commercieel. Gemaakt met hulp van Claude.

Uitgezonderd zijn gegevens van anderen, die hun eigen voorwaarden houden: hoogtekaart AHN en BAG (open data), luchtfoto's van Beeldmateriaal.nl via PDOK (CC BY 4.0, uitsnede) en buurpanden 3DBAG (CC BY 4.0, 3D geoinformation / 3DGI).

De foto's in `referentie/` zijn niet opgenomen, omdat de rechten bij de makers liggen. Herkomst en licentie van de Commons-foto's staan in `referentie/commons.json`.

## Bijwerken
Het FreeCAD-bestand in `model/` is de bron. Na een push leest GitHub het opnieuw in en werkt het de [pagina op de site](https://nelleke-3d-modelleke.github.io/molen-twee-vrienden/) bij, met de 3D-weergave. De beelden in `renders/` maak je zelf opnieuw met de [tooling](https://github.com/nelleke-3d-modelleke/tooling) (`scene`, daarna `render` of `renders`); FreeCAD en Blender zitten daarin. Let op: `bouw` maakt het model opnieuw uit de scripts en overschrijft wijzigingen die met de hand in FreeCAD zijn gedaan.
