---
type: "Dataset"
title: "layer_deforestacion_5fxh4i"
description: "Capa vectorial sinacar:layer_deforestacion_5fxh4i de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "inra_sinacar"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_deforestacion_5fxh4i"
    title: "Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_deforestacion_5fxh4i)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_deforestacion_5fxh4i/metadata.json"
    title: "Metadatos de sinacar:layer_deforestacion_5fxh4i en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_deforestacion_5fxh4i/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_deforestacion_5fxh4i"
    alt_label:
      - "sinacar:layer_deforestacion_5fxh4i"
      - "geodatosbolivia_inra_sinacar_sinacar_layer_deforestacion_5fxh4i"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_deforestacion_5fxh4i/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 54618976
      sha256: "1f5a23dbf4bbdb8dd94280d469cbb2227fa03253ab738a773bf25e2558d2c1d0"
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_deforestacion_5fxh4i/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 660306001
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_deforestacion_5fxh4i/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51912288
      sha256: "2cf962b5cb24d175ddb3ec6bc2ae17fd9ce25d10b48e2300027b5070a3ebf14f"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/inra_sinacar.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_deforestacion_5fxh4i/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_deforestacion_5fxh4i/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_deforestacion_5fxh4i/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567602, -22.867963, -57.457863, -9.683479]
---

# layer_deforestacion_5fxh4i

Capa vectorial sinacar:layer_deforestacion_5fxh4i de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sinacar:layer_deforestacion_5fxh4i`[^metadata]
- **Fuente:** [Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)](../services/inra_sinacar.md)
- **Ítem Archive.org:** [`geodatosbolivia_inra_sinacar_sinacar_layer_deforestacion_5fxh4i`](https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_deforestacion_5fxh4i)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1000000
- **Extensión WGS84:** `[-69.567602, -22.867963, -57.457863, -9.683479]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_deforestacion_5fxh4i/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_deforestacion_5fxh4i) (`https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_deforestacion_5fxh4i`).
[^metadata]: Metadatos de sinacar:layer_deforestacion_5fxh4i en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_deforestacion_5fxh4i/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_deforestacion_5fxh4i/datapackage.json`).
