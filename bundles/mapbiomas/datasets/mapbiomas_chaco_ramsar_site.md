---
type: "Dataset"
title: "ramsar_site"
description: "Capa vectorial mapbiomas-chaco:ramsar_site de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_chaco_ramsar_site"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_chaco_ramsar_site)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_ramsar_site/metadata.json"
    title: "Metadatos de mapbiomas-chaco:ramsar_site en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_ramsar_site/datapackage.json"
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
      - "mapbiomas-chaco:ramsar_site"
      - "geodatosbolivia_mapbiomas_mapbiomas_chaco_ramsar_site"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_chaco_ramsar_site/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 74207
      sha256: "30ef2a916825da94747cce3a8c933b009955b85d109a4e4baea6441ee32da469"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_chaco_ramsar_site/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 260290
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_chaco_ramsar_site/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38230
      sha256: "5d254ed369aa9006ce63e1491556d93ee7667b42713d4f1f7f18a7d85bca02c6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_ramsar_site/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_ramsar_site/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_ramsar_site/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.3536, -33.8193, -57.0881, -17.9653]
---

# ramsar_site

Capa vectorial mapbiomas-chaco:ramsar_site de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-chaco:ramsar_site`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_chaco_ramsar_site`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_chaco_ramsar_site)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13
- **Extensión WGS84:** `[-67.3536, -33.8193, -57.0881, -17.9653]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_ramsar_site/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_chaco_ramsar_site) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_chaco_ramsar_site`).
[^metadata]: Metadatos de mapbiomas-chaco:ramsar_site en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_ramsar_site/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_chaco_ramsar_site/datapackage.json`).
