---
type: "Dataset"
title: "OMVS_SW_OSM_waterway_river_line"
description: "Capa vectorial omvs:OSM_waterway_river_line de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_osm_waterway_river_line"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_osm_waterway_river_line)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_river_line/metadata.json"
    title: "Metadatos de omvs:OSM_waterway_river_line en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_river_line/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "OMVS_SW_OSM_waterway_river_line"
    alt_label:
      - "omvs:OSM_waterway_river_line"
      - "geodatosbolivia_mmaya_oieau_omvs_osm_waterway_river_line"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_osm_waterway_river_line/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2761573
      sha256: "a06c02f2b6c4c9c4aede3b9f4dffd19a84123ae580440e9d690ad75dc33ef523"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_osm_waterway_river_line/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10113223
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_omvs_osm_waterway_river_line/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 425232
      sha256: "5bc513384367cc0e6cccd6c0fc85d54abc9758b9ab085f1e271bc908d8ae1850"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_river_line/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_river_line/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_river_line/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-16.508887, 10.39148, -7.138989, 17.39196]
---

# OMVS_SW_OSM_waterway_river_line

Capa vectorial omvs:OSM_waterway_river_line de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `omvs:OSM_waterway_river_line`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_omvs_osm_waterway_river_line`](https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_osm_waterway_river_line)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1451
- **Extensión WGS84:** `[-16.508887, 10.39148, -7.138989, 17.39196]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_river_line/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_omvs_osm_waterway_river_line) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_omvs_osm_waterway_river_line`).
[^metadata]: Metadatos de omvs:OSM_waterway_river_line en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_river_line/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/omvs_osm_waterway_river_line/datapackage.json`).
