---
type: "Dataset"
title: "ramsar_site"
description: "Capa vectorial mapbiomas-paraguay:ramsar_site de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_ramsar_site"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_paraguay_ramsar_site)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ramsar_site/metadata.json"
    title: "Metadatos de mapbiomas-paraguay:ramsar_site en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ramsar_site/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ramsar_site"
    alt_label:
      - "mapbiomas-paraguay:ramsar_site"
      - "geodatosbolivia_mapbiomas_mapbiomas_paraguay_ramsar_site"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_ramsar_site/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10325
      sha256: "f5490416a6d520f4fb0938a5a67f22ece68ea432db50ab5ce0bdeb6a50a20dba"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_ramsar_site/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17210
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_ramsar_site/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23406
      sha256: "9d8c9deb915f3bebc7589cac076ccfcf35499046e619d17900db16ada3d6fc72"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ramsar_site/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ramsar_site/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ramsar_site/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-60.7389, -26.3669, -57.228, -19.5452]
---

# ramsar_site

Capa vectorial mapbiomas-paraguay:ramsar_site de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-paraguay:ramsar_site`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_paraguay_ramsar_site`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_ramsar_site)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-60.7389, -26.3669, -57.228, -19.5452]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ramsar_site/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_paraguay_ramsar_site) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_ramsar_site`).
[^metadata]: Metadatos de mapbiomas-paraguay:ramsar_site en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ramsar_site/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_ramsar_site/datapackage.json`).
