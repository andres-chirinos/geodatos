---
type: "Dataset"
title: "ramsar_sites"
description: "Capa vectorial mapbiomas-venezuela:ramsar_sites de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_ramsar_sites"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_ramsar_sites)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_ramsar_sites/metadata.json"
    title: "Metadatos de mapbiomas-venezuela:ramsar_sites en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_ramsar_sites/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ramsar_sites"
    alt_label:
      - "mapbiomas-venezuela:ramsar_sites"
      - "geodatosbolivia_mapbiomas_mapbiomas_venezuela_ramsar_sites"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_ramsar_sites/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9289
      sha256: "cefd7cc8fb61e1c5a4b847b6dcd17d23340ec725d78954ccbb445787471e8e7c"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_ramsar_sites/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19167
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_venezuela_ramsar_sites/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21029
      sha256: "9816b7b30d5e23050dec0f4774ab719e3b4b4ea896f68d0b84ef609b90226723"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_ramsar_sites/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_ramsar_sites/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_ramsar_sites/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.555, 10.1878, -64.0286, 12.0667]
---

# ramsar_sites

Capa vectorial mapbiomas-venezuela:ramsar_sites de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-venezuela:ramsar_sites`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_venezuela_ramsar_sites`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_ramsar_sites)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-71.555, 10.1878, -64.0286, 12.0667]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_ramsar_sites/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_venezuela_ramsar_sites) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_venezuela_ramsar_sites`).
[^metadata]: Metadatos de mapbiomas-venezuela:ramsar_sites en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_ramsar_sites/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_venezuela_ramsar_sites/datapackage.json`).
