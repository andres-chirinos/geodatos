---
type: "Dataset"
title: "municipality"
description: "Capa vectorial mapbiomas-brasil:municipality de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_municipality/metadata.json"
    title: "Metadatos de mapbiomas-brasil:municipality en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_municipality/datapackage.json"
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
      - "mapbiomas-brasil:municipality"
      - "geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 57756540
      sha256: "c54a5c42864909959b77a98f8383c137264bd716f308f0613b3fbe8924445ee0"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 332897965
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21579732
      sha256: "56dc2f185f43513d929f5a4e3f9dbd6bf31397c8ec0bda1df0ec0532f85ffc91"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_municipality/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_municipality/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_municipality/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.9904, -33.7512, -28.8476, 5.2718]
---

# municipality

Capa vectorial mapbiomas-brasil:municipality de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-brasil:municipality`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5572
- **Extensión WGS84:** `[-73.9904, -33.7512, -28.8476, 5.2718]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_municipality/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_brasil_municipality`).
[^metadata]: Metadatos de mapbiomas-brasil:municipality en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_municipality/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_brasil_municipality/datapackage.json`).
