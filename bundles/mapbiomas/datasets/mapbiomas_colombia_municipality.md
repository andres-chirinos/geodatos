---
type: "Dataset"
title: "municipality"
description: "Capa vectorial mapbiomas-colombia:municipality de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_municipality"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_municipality)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_municipality/metadata.json"
    title: "Metadatos de mapbiomas-colombia:municipality en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_municipality/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "municipality"
    alt_label:
      - "mapbiomas-colombia:municipality"
      - "geodatosbolivia_mapbiomas_mapbiomas_colombia_municipality"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_municipality/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17754477
      sha256: "a2133a5f09584cfd49cbc553012c32be4b63d994172fcbb3911da355574af7f7"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_municipality/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 98982633
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_colombia_municipality/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5253285
      sha256: "aed690d72fd9cce5b0d2f15eaf159f1f2e217a7de164a8d0265c46f0a33fc40c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_municipality/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_municipality/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_municipality/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-81.7448, -4.2259, -66.8569, 13.4038]
---

# municipality

Capa vectorial mapbiomas-colombia:municipality de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-colombia:municipality`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_colombia_municipality`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_municipality)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1157
- **Extensión WGS84:** `[-81.7448, -4.2259, -66.8569, 13.4038]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_municipality/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_colombia_municipality) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_colombia_municipality`).
[^metadata]: Metadatos de mapbiomas-colombia:municipality en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_municipality/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_colombia_municipality/datapackage.json`).
