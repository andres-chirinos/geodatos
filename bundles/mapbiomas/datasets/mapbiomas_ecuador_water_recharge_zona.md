---
type: "Dataset"
title: "water_recharge_zona"
description: "Capa vectorial mapbiomas-ecuador:water_recharge_zona de MapBiomas archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mapbiomas"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_water_recharge_zona"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_water_recharge_zona)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_water_recharge_zona/metadata.json"
    title: "Metadatos de mapbiomas-ecuador:water_recharge_zona en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_water_recharge_zona/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "water_recharge_zona"
    alt_label:
      - "mapbiomas-ecuador:water_recharge_zona"
      - "geodatosbolivia_mapbiomas_mapbiomas_ecuador_water_recharge_zona"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_water_recharge_zona/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 38236
      sha256: "40cd1c347328a71a1b7c60a42ba41bbac5ba8f21f25ff5942b299336562d3461"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_water_recharge_zona/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 151898
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_water_recharge_zona/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45179
      sha256: "9dd179f185293ece33a4a2e98a2fe8c1892a231460bff07561edcfd6efdc4dab"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mapbiomas.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_water_recharge_zona/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_water_recharge_zona/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_water_recharge_zona/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-79.4368, -3.173, -78.8885, -2.6003]
---

# water_recharge_zona

Capa vectorial mapbiomas-ecuador:water_recharge_zona de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-ecuador:water_recharge_zona`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_ecuador_water_recharge_zona`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_water_recharge_zona)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-79.4368, -3.173, -78.8885, -2.6003]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_water_recharge_zona/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_water_recharge_zona) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_water_recharge_zona`).
[^metadata]: Metadatos de mapbiomas-ecuador:water_recharge_zona en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_water_recharge_zona/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_water_recharge_zona/datapackage.json`).
