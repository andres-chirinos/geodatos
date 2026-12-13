---
type: "Dataset"
title: "watershed"
description: "Capa vectorial mapbiomas-pampa-col3:watershed de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_watershed"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_watershed)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_watershed/metadata.json"
    title: "Metadatos de mapbiomas-pampa-col3:watershed en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_watershed/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "watershed"
    alt_label:
      - "mapbiomas-pampa-col3:watershed"
      - "geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_watershed"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_watershed/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1026669
      sha256: "74d55e2f74dd2efb09e3f2a7dcf226bb440b75f2a6ea5d63d02bbcb7a0433145"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_watershed/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3961104
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_watershed/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 340655
      sha256: "adf1c13495fc3ddf0da9f666760ac1986ebcf7e35b22a1d0f247a1cd348ef09d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_watershed/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_watershed/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_watershed/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.2865, -39.0045, -50.0527, -27.3149]
---

# watershed

Capa vectorial mapbiomas-pampa-col3:watershed de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-pampa-col3:watershed`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_watershed`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_watershed)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 75
- **Extensión WGS84:** `[-67.2865, -39.0045, -50.0527, -27.3149]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_watershed/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_watershed) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_watershed`).
[^metadata]: Metadatos de mapbiomas-pampa-col3:watershed en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_watershed/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_watershed/datapackage.json`).
