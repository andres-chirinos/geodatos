---
type: "Dataset"
title: "private_conservation_areas"
description: "Capa vectorial mapbiomas-peru:private_conservation_areas de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_private_conservation_areas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_private_conservation_areas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_private_conservation_areas/metadata.json"
    title: "Metadatos de mapbiomas-peru:private_conservation_areas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_private_conservation_areas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "private_conservation_areas"
    alt_label:
      - "mapbiomas-peru:private_conservation_areas"
      - "geodatosbolivia_mapbiomas_mapbiomas_peru_private_conservation_areas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_private_conservation_areas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 191270
      sha256: "8224e1ff95c0c59fe740230597f8850446eb393bf4a202f9b23f31d0c5d755ef"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_private_conservation_areas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 829255
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_peru_private_conservation_areas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 54115
      sha256: "97dc1c2aebec95dcca7e5842cde86682ca30f65c2e2009adf5fa87d3caaa4318"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_private_conservation_areas/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_private_conservation_areas/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_private_conservation_areas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-80.6172, -16.8888, -68.7039, -3.6461]
---

# private_conservation_areas

Capa vectorial mapbiomas-peru:private_conservation_areas de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-peru:private_conservation_areas`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_peru_private_conservation_areas`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_private_conservation_areas)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4674`
- **Número de entidades:** 210
- **Extensión WGS84:** `[-80.6172, -16.8888, -68.7039, -3.6461]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_private_conservation_areas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_peru_private_conservation_areas) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_peru_private_conservation_areas`).
[^metadata]: Metadatos de mapbiomas-peru:private_conservation_areas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_private_conservation_areas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_peru_private_conservation_areas/datapackage.json`).
