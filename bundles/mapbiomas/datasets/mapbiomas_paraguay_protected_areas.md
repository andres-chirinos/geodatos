---
type: "Dataset"
title: "protected_areas"
description: "Capa vectorial mapbiomas-paraguay:protected_areas de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_protected_areas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_paraguay_protected_areas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_protected_areas/metadata.json"
    title: "Metadatos de mapbiomas-paraguay:protected_areas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_protected_areas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "protected_areas"
    alt_label:
      - "mapbiomas-paraguay:protected_areas"
      - "geodatosbolivia_mapbiomas_mapbiomas_paraguay_protected_areas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_protected_areas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 155396
      sha256: "f32db7346b852973e602daf6845d29309d9ab38b0535e540b6d910bd55020bc6"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_protected_areas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 666814
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_paraguay_protected_areas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 77522
      sha256: "f674bd79db98603dc8ec989a8e4f843badde3f6f8027a8c816395721bf5608b7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_protected_areas/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_protected_areas/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_protected_areas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-62.4377, -27.5054, -54.2815, -19.2896]
---

# protected_areas

Capa vectorial mapbiomas-paraguay:protected_areas de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-paraguay:protected_areas`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_paraguay_protected_areas`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_protected_areas)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 110
- **Extensión WGS84:** `[-62.4377, -27.5054, -54.2815, -19.2896]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_protected_areas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_paraguay_protected_areas) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_paraguay_protected_areas`).
[^metadata]: Metadatos de mapbiomas-paraguay:protected_areas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_protected_areas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_paraguay_protected_areas/datapackage.json`).
