---
type: "Dataset"
title: "departamento"
description: "Capa vectorial mapbiomas-bolivia:departamento de MapBiomas archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_departamento"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bolivia_departamento)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_departamento/metadata.json"
    title: "Metadatos de mapbiomas-bolivia:departamento en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_departamento/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "departamento"
    alt_label:
      - "mapbiomas-bolivia:departamento"
      - "geodatosbolivia_mapbiomas_mapbiomas_bolivia_departamento"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_departamento/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 836103
      sha256: "d4acd6a459abe9be6307ca167a5c1232cf617b0a4355934904109a2f84e592e8"
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_departamento/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3813785
    - ref: "https://archive.org/download/geodatosbolivia_mapbiomas_mapbiomas_bolivia_departamento/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 203735
      sha256: "e6dd00d6c3b36b77c02cc4e332a48001e6c96889617db7ee5dea519eab9b4e9a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_departamento/collection.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_departamento/datapackage.json"
      format: "application/json"
      publisher:
        name: "MapBiomas"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_departamento/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.6444, -22.898, -57.4534, -9.6648]
---

# departamento

Capa vectorial mapbiomas-bolivia:departamento de MapBiomas archivada en Archive.org.

## Ficha técnica

- **Capa original:** `mapbiomas-bolivia:departamento`[^metadata]
- **Fuente:** [MapBiomas](../services/mapbiomas.md)
- **Ítem Archive.org:** [`geodatosbolivia_mapbiomas_mapbiomas_bolivia_departamento`](https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_departamento)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.6444, -22.898, -57.4534, -9.6648]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_departamento/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mapbiomas_mapbiomas_bolivia_departamento) (`https://archive.org/details/geodatosbolivia_mapbiomas_mapbiomas_bolivia_departamento`).
[^metadata]: Metadatos de mapbiomas-bolivia:departamento en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_departamento/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mapbiomas/mapbiomas_bolivia_departamento/datapackage.json`).
