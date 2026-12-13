---
type: "Dataset"
title: "settlement"
description: "Capa vectorial mapbiomas-brasil:settlement de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_settlement"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_settlement)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_settlement/metadata.json"
    title: "Metadatos de mapbiomas-brasil:settlement en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_settlement/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "settlement"
    alt_label:
      - "mapbiomas-brasil:settlement"
      - "geodatosbolivia_mapbiomas_mapbiomas_brasil_settlement"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_settlement/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9931017
      sha256: "a0cefe17b65673747bd51df60f85c7cde7c70f21a75b18b9547a92613e4c1bfe"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_settlement/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 50351172
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_settlement/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2491218
      sha256: "b12ccd77a4f6fee65d4d9dc239f8c424046e4b7a892bd4a1aef240f89f239127"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_settlement/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_settlement/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_settlement/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.5131, -32.2119, -34.788, 3.9592]
---

# settlement

Capa vectorial mapbiomas-brasil:settlement de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-brasil:settlement`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_brasil_settlement`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_settlement)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7990
- **Extensión WGS84:** `[-73.5131, -32.2119, -34.788, 3.9592]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_settlement/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_settlement) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_settlement`).
[^metadata]: Metadatos de mapbiomas-brasil:settlement en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_settlement/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_settlement/datapackage.json`).
