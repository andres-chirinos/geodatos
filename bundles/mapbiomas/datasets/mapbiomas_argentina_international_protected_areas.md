---
type: "Dataset"
title: "international_protected_areas"
description: "Capa vectorial mapbiomas-argentina:international_protected_areas de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_international_protected_areas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_argentina_international_protected_areas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_international_protected_areas/metadata.json"
    title: "Metadatos de mapbiomas-argentina:international_protected_areas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_international_protected_areas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "international_protected_areas"
    alt_label:
      - "mapbiomas-argentina:international_protected_areas"
      - "geodatosbolivia_mapbiomas_mapbiomas_argentina_international_protected_areas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_international_protected_areas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 467065
      sha256: "553df675d84116f64d64acf037f5ebb761e6d9aca1b943c36c37646a7292c5b9"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_international_protected_areas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2160468
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_international_protected_areas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 94083
      sha256: "c6e062559dcbe3dccb987cfdf41f5b1a2ad2abda9948afbafe22dd855536c391"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_international_protected_areas/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_international_protected_areas/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_international_protected_areas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.5497, -54.7726, -53.6606, -21.8177]
---

# international_protected_areas

Capa vectorial mapbiomas-argentina:international_protected_areas de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-argentina:international_protected_areas`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_argentina_international_protected_areas`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_international_protected_areas)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 45
- **Extensión WGS84:** `[-73.5497, -54.7726, -53.6606, -21.8177]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_international_protected_areas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_argentina_international_protected_areas) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_international_protected_areas`).
[^metadata]: Metadatos de mapbiomas-argentina:international_protected_areas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_international_protected_areas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_international_protected_areas/datapackage.json`).
