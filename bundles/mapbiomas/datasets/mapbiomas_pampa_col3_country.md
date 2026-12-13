---
type: "Dataset"
title: "country"
description: "Capa vectorial mapbiomas-pampa-col3:country de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_country"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_country)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_country/metadata.json"
    title: "Metadatos de mapbiomas-pampa-col3:country en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_country/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "country"
    alt_label:
      - "mapbiomas-pampa-col3:country"
      - "geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_country"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_country/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 621477
      sha256: "7e7701506179496286f9580ab1baac5a220fa57e819962e1ee994eb08713b6a8"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_country/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2434327
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_country/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 154410
      sha256: "c8947a43bf26cfb63572aa126ff0ca920efaf1cb3ac2c44cfaae81141c21661b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_country/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_country/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_country/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.2865, -39.0045, -50.0527, -27.3054]
---

# country

Capa vectorial mapbiomas-pampa-col3:country de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-pampa-col3:country`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_country`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_country)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-67.2865, -39.0045, -50.0527, -27.3054]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_country/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_country) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_pampa_col3_country`).
[^metadata]: Metadatos de mapbiomas-pampa-col3:country en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_country/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_pampa_col3_country/datapackage.json`).
