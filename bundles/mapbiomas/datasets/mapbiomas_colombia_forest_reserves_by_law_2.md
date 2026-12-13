---
type: "Dataset"
title: "forest_reserves_by_Law_2"
description: "Capa vectorial mapbiomas-colombia:forest_reserves_by_Law_2 de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_forest_reserves_by_law_2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_forest_reserves_by_law_2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_forest_reserves_by_law_2/metadata.json"
    title: "Metadatos de mapbiomas-colombia:forest_reserves_by_Law_2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_forest_reserves_by_law_2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "forest_reserves_by_Law_2"
    alt_label:
      - "mapbiomas-colombia:forest_reserves_by_Law_2"
      - "geodatosbolivia_mapbiomas_mapbiomas_colombia_forest_reserves_by_law_2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_forest_reserves_by_law_2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 491235
      sha256: "216039b796aaad1cfa079ba22c150f6de430d7614a4bab96fb02c1cc86a31e23"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_forest_reserves_by_law_2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2426285
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_forest_reserves_by_law_2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 64906
      sha256: "f803809165613c9e6b4f690dbc039a22205a352be609825bc6b794ea855eea7c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_forest_reserves_by_law_2/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_forest_reserves_by_law_2/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_forest_reserves_by_law_2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-81.7448, 1.5819, -67.4237, 13.4038]
---

# forest_reserves_by_Law_2

Capa vectorial mapbiomas-colombia:forest_reserves_by_Law_2 de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-colombia:forest_reserves_by_Law_2`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_colombia_forest_reserves_by_law_2`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_forest_reserves_by_law_2)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-81.7448, 1.5819, -67.4237, 13.4038]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_forest_reserves_by_law_2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_forest_reserves_by_law_2) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_forest_reserves_by_law_2`).
[^metadata]: Metadatos de mapbiomas-colombia:forest_reserves_by_Law_2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_forest_reserves_by_law_2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_forest_reserves_by_law_2/datapackage.json`).
