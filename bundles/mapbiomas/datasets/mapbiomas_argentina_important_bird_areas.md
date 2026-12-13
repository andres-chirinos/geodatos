---
type: "Dataset"
title: "important_bird_areas"
description: "Capa vectorial mapbiomas-argentina:important_bird_areas de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_important_bird_areas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_argentina_important_bird_areas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_important_bird_areas/metadata.json"
    title: "Metadatos de mapbiomas-argentina:important_bird_areas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_important_bird_areas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "important_bird_areas"
    alt_label:
      - "mapbiomas-argentina:important_bird_areas"
      - "geodatosbolivia_mapbiomas_mapbiomas_argentina_important_bird_areas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_important_bird_areas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 208768
      sha256: "7c43a873bd696ad222566c7b213689cfe4e30d28db4e43e0da2ffe3b636b8992"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_important_bird_areas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 705936
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_argentina_important_bird_areas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 96458
      sha256: "347a72837f3af9b8883fab32842ec66865b63a941042296c931b426e82f732dd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_important_bird_areas/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_important_bird_areas/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_important_bird_areas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.5582, -54.9574, -53.657, -21.9145]
---

# important_bird_areas

Capa vectorial mapbiomas-argentina:important_bird_areas de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-argentina:important_bird_areas`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_argentina_important_bird_areas`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_important_bird_areas)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 275
- **Extensión WGS84:** `[-73.5582, -54.9574, -53.657, -21.9145]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_important_bird_areas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_argentina_important_bird_areas) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_argentina_important_bird_areas`).
[^metadata]: Metadatos de mapbiomas-argentina:important_bird_areas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_important_bird_areas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_argentina_important_bird_areas/datapackage.json`).
