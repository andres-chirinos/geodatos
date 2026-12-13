---
type: "Dataset"
title: "conservation_and_sustainable_use_area"
description: "Capa vectorial mapbiomas-ecuador:conservation_and_sustainable_use_area de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_conservation_and_sustainable_use_area"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_conservation_and_sustainable_use_area)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_conservation_and_sustainable_use_area/metadata.json"
    title: "Metadatos de mapbiomas-ecuador:conservation_and_sustainable_use_area en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_conservation_and_sustainable_use_area/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "conservation_and_sustainable_use_area"
    alt_label:
      - "mapbiomas-ecuador:conservation_and_sustainable_use_area"
      - "geodatosbolivia_mapbiomas_mapbiomas_ecuador_conservation_and_sustainable_use_area"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_conservation_and_sustainable_use_area/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 674582
      sha256: "9d7ff9e4c44277b7d01f387eea70027803eb1ef4e63b2ce880e20168da2caf50"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_conservation_and_sustainable_use_area/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3122204
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_conservation_and_sustainable_use_area/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 170987
      sha256: "ea00816293b927babf6689f4c754f347db05a393898df0bf085903203e3a5679"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_conservation_and_sustainable_use_area/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_conservation_and_sustainable_use_area/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_conservation_and_sustainable_use_area/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-80.5144, -5.0135, -75.6139, 0.9168]
---

# conservation_and_sustainable_use_area

Capa vectorial mapbiomas-ecuador:conservation_and_sustainable_use_area de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-ecuador:conservation_and_sustainable_use_area`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_ecuador_conservation_and_sustainable_use_area`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_conservation_and_sustainable_use_area)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 58
- **Extensión WGS84:** `[-80.5144, -5.0135, -75.6139, 0.9168]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_conservation_and_sustainable_use_area/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_conservation_and_sustainable_use_area) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_conservation_and_sustainable_use_area`).
[^metadata]: Metadatos de mapbiomas-ecuador:conservation_and_sustainable_use_area en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_conservation_and_sustainable_use_area/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_conservation_and_sustainable_use_area/datapackage.json`).
