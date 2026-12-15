# Datenquellen (Karten)

- `data/europa-1914.json`: Grenzen von 1914 aus historical-basemaps (world_1914, GPL-3.0); Bayern-Umriss und Flüsse aus Natural Earth (gemeinfrei).
- `data/europa-hoehe.npz` (Runde 7c): Höhenraster Europa, etwa 1,5 km Raster, abgeleitet aus den Terrain Tiles (Terrarium, Zoom 6) von Mapzen/AWS Open Data
  (`elevation-tiles-prod`). Zugrunde liegende Daten u. a. SRTM, GMTED2010, ETOPO1, EU-DEM (produced using Copernicus data and information funded by the
  European Union – EU-DEM layers). Nur für die Schummerung der Karten verwendet; Meer = 0.
