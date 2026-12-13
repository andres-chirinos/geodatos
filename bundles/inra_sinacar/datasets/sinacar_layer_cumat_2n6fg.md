---
type: "Dataset"
title: "layer_cumat_2n6fg"
description: "Capa vectorial sinacar:layer_cumat_2n6fg de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_cumat_2n6fg"
    title: "Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_cumat_2n6fg)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_cumat_2n6fg/metadata.json"
    title: "Metadatos de sinacar:layer_cumat_2n6fg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_cumat_2n6fg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_cumat_2n6fg"
    alt_label:
      - "sinacar:layer_cumat_2n6fg"
      - "geodatosbolivia_inra_sinacar_sinacar_layer_cumat_2n6fg"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_cumat_2n6fg/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2170686
      sha256: "33abe6a8fd75202c1e1f78b418763dc4937b72478da1ae77758fe9cb20281091"
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_cumat_2n6fg/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10853561
    - ref: "https://archive.org/download/geodatosbolivia_inra_sinacar_sinacar_layer_cumat_2n6fg/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1187066
      sha256: "19bac1336fd629d6911e8777c2e7227f38842a1a3ef91beac472a3f6b71929fa"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_cumat_2n6fg/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_cumat_2n6fg/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_cumat_2n6fg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.051704, -22.917561, -57.458401, -9.658174]
---

# layer_cumat_2n6fg

Capa vectorial sinacar:layer_cumat_2n6fg de Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sinacar:layer_cumat_2n6fg`[^metadata]
- **Fuente:** [Sistema Nacional de Catastro Rural Ambiental (SINACAR) del Instituto Nacional de Reforma Agraria (INRA)](../services/inra_sinacar.md)
- **Ítem Archive.org:** [`geodatosbolivia_inra_sinacar_sinacar_layer_cumat_2n6fg`](https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_cumat_2n6fg)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 180
- **Extensión WGS84:** `[-70.051704, -22.917561, -57.458401, -9.658174]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_cumat_2n6fg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_inra_sinacar_sinacar_layer_cumat_2n6fg) (`https://archive.org/details/geodatosbolivia_inra_sinacar_sinacar_layer_cumat_2n6fg`).
[^metadata]: Metadatos de sinacar:layer_cumat_2n6fg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_cumat_2n6fg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/inra_sinacar/sinacar_layer_cumat_2n6fg/datapackage.json`).
