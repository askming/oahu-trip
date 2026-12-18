# Oʻahu trip: itinerary map

Day-by-day itinerary for a family trip to Oʻahu.

- `index.html`: 3D island map (three.js). Pick a day, then click a stop to drive there.
- `flat.html`: 2D map (Leaflet).

## Rebuild

Itinerary, stop details and coordinates are in `build/stops.py`.

```sh
python3 build/fetch_routes.py build build/routes.json   # driving routes (OSRM), only when stops change
python3 -E build/fetch_dem.py build/dem_tiles build/dem.json   # elevation grid (AWS Terrarium tiles), one-time
python3 build/build_map3d.py build index.html
python3 build/build_map.py build flat.html
```

Drive times are OpenStreetMap routing estimates without traffic. Map data © OpenStreetMap contributors; elevation from AWS Terrain Tiles; basemap tiles © Esri.
