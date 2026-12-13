---
type: "Dataset"
title: "ramsar_wetland"
description: "Capa vectorial mapbiomas-ecuador:ramsar_wetland de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_ramsar_wetland"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_ramsar_wetland)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_ramsar_wetland/metadata.json"
    title: "Metadatos de mapbiomas-ecuador:ramsar_wetland en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_ramsar_wetland/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ramsar_wetland"
    alt_label:
      - "mapbiomas-ecuador:ramsar_wetland"
      - "geodatosbolivia_mapbiomas_mapbiomas_ecuador_ramsar_wetland"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_ramsar_wetland/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 194773
      sha256: "a06c02e25e51b0c62ae50c8abb8879869bc974e9583ec2e373296a9e9932b4e4"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_ramsar_wetland/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 833850
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_ecuador_ramsar_wetland/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46382
      sha256: "b0910fe2f23b0cae92b1764b805b3d5d164faf88d360b6c0dd994e12ffeaf9ca"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_ramsar_wetland/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_ramsar_wetland/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_ramsar_wetland/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-90.9998, -4.7977, -75.189, 1.4609]
---

# ramsar_wetland

Capa vectorial mapbiomas-ecuador:ramsar_wetland de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-ecuador:ramsar_wetland`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_ecuador_ramsar_wetland`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_ramsar_wetland)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-90.9998, -4.7977, -75.189, 1.4609]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_ramsar_wetland/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_ecuador_ramsar_wetland) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_ecuador_ramsar_wetland`).
[^metadata]: Metadatos de mapbiomas-ecuador:ramsar_wetland en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_ramsar_wetland/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_ecuador_ramsar_wetland/datapackage.json`).
