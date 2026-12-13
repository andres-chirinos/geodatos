---
type: "Dataset"
title: "sitios-ramsar"
description: "Capa vectorial mapbiomas-bolivia:sitios-ramsar de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_sitios_ramsar"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bolivia_sitios_ramsar)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_sitios_ramsar/metadata.json"
    title: "Metadatos de mapbiomas-bolivia:sitios-ramsar en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_sitios_ramsar/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sitios-ramsar"
    alt_label:
      - "mapbiomas-bolivia:sitios-ramsar"
      - "geodatosbolivia_mapbiomas_mapbiomas_bolivia_sitios_ramsar"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_sitios_ramsar/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 204160
      sha256: "179513d8789113a1500c410d7a823287a2092c88ef37907d1ea19b1ac386a9a7"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_sitios_ramsar/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 637245
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_sitios_ramsar/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 77235
      sha256: "c4159c9d38f3ff014aaf6831204e8eebc8d5778d3448978d403afd844ac4ec76"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_sitios_ramsar/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_sitios_ramsar/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_sitios_ramsar/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.3966, -22.3928, -57.4534, -10.4668]
---

# sitios-ramsar

Capa vectorial mapbiomas-bolivia:sitios-ramsar de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-bolivia:sitios-ramsar`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_bolivia_sitios_ramsar`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_sitios_ramsar)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-69.3966, -22.3928, -57.4534, -10.4668]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_sitios_ramsar/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bolivia_sitios_ramsar) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_sitios_ramsar`).
[^metadata]: Metadatos de mapbiomas-bolivia:sitios-ramsar en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_sitios_ramsar/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_sitios_ramsar/datapackage.json`).
