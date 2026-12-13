---
type: "Dataset"
title: "layer_rios_principales_v19edh"
description: "Capa vectorial infospie:layer_rios_principales_v19edh de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "minplanifica"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_rios_principales_v19edh"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_rios_principales_v19edh)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_rios_principales_v19edh/metadata.json"
    title: "Metadatos de infospie:layer_rios_principales_v19edh en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_rios_principales_v19edh/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_rios_principales_v19edh"
    alt_label:
      - "infospie:layer_rios_principales_v19edh"
      - "geodatosbolivia_minplanifica_infospie_layer_rios_principales_v19edh"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_rios_principales_v19edh/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1195256
      sha256: "9055a51db4f92bca5987dab6dc834b58d50d9c6b2c4e60b862ff533a3940b3c0"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_rios_principales_v19edh/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2677558
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_rios_principales_v19edh/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 213577
      sha256: "26d51cd550d2ea615787bc14592304eb094e9e5670766c76cb1629ec9bc28ed9"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/minplanifica.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_rios_principales_v19edh/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_rios_principales_v19edh/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_rios_principales_v19edh/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.540766, -22.868909, -57.719822, -9.677112]
---

# layer_rios_principales_v19edh

Capa vectorial infospie:layer_rios_principales_v19edh de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_rios_principales_v19edh`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_rios_principales_v19edh`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_rios_principales_v19edh)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 190
- **Extensión WGS84:** `[-69.540766, -22.868909, -57.719822, -9.677112]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_rios_principales_v19edh/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_rios_principales_v19edh) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_rios_principales_v19edh`).
[^metadata]: Metadatos de infospie:layer_rios_principales_v19edh en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_rios_principales_v19edh/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_rios_principales_v19edh/datapackage.json`).
