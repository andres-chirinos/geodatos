---
type: "Dataset"
title: "national_protected_areas"
description: "Capa vectorial mapbiomas-uruguay:national_protected_areas de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_uruguay_national_protected_areas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_uruguay_national_protected_areas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_national_protected_areas/metadata.json"
    title: "Metadatos de mapbiomas-uruguay:national_protected_areas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_national_protected_areas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "national_protected_areas"
    alt_label:
      - "mapbiomas-uruguay:national_protected_areas"
      - "geodatosbolivia_mapbiomas_mapbiomas_uruguay_national_protected_areas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_uruguay_national_protected_areas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 121245
      sha256: "41dd52d701857750f1a15906f82da834714ced549900532c5118a3637896dbff"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_uruguay_national_protected_areas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 443477
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_uruguay_national_protected_areas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51806
      sha256: "6a1d0e7abb0be4df6e5b84569d3e260c2a00f88b79beaab84a8b79933488c7bb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_national_protected_areas/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_national_protected_areas/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_national_protected_areas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-58.4194, -34.9782, -53.4055, -30.1907]
---

# national_protected_areas

Capa vectorial mapbiomas-uruguay:national_protected_areas de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-uruguay:national_protected_areas`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_uruguay_national_protected_areas`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_uruguay_national_protected_areas)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-58.4194, -34.9782, -53.4055, -30.1907]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_national_protected_areas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_uruguay_national_protected_areas) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_uruguay_national_protected_areas`).
[^metadata]: Metadatos de mapbiomas-uruguay:national_protected_areas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_national_protected_areas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_uruguay_national_protected_areas/datapackage.json`).
