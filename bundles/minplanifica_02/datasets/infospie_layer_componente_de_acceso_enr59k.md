---
type: "Dataset"
title: "layer_componente_de_acceso_enr59k"
description: "Capa vectorial infospie:layer_componente_de_acceso_enr59k de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_componente_de_acceso_enr59k"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_componente_de_acceso_enr59k)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_componente_de_acceso_enr59k/metadata.json"
    title: "Metadatos de infospie:layer_componente_de_acceso_enr59k en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_componente_de_acceso_enr59k/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "layer_componente_de_acceso_enr59k"
    alt_label:
      - "infospie:layer_componente_de_acceso_enr59k"
      - "geodatosbolivia_minplanifica_infospie_layer_componente_de_acceso_enr59k"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_componente_de_acceso_enr59k/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7896677
      sha256: "d369ee818a423211c9019c8dfdb5b3c519b4d3ef96ea8f97345d2f9ae2714811"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_componente_de_acceso_enr59k/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26635416
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_infospie_layer_componente_de_acceso_enr59k/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2039839
      sha256: "d712d1dd6d25406f0f74b6c124df8a480a6ac0cf7373f02cfc53b671d98d0f27"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_componente_de_acceso_enr59k/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_componente_de_acceso_enr59k/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_componente_de_acceso_enr59k/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# layer_componente_de_acceso_enr59k

Capa vectorial infospie:layer_componente_de_acceso_enr59k de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `infospie:layer_componente_de_acceso_enr59k`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_infospie_layer_componente_de_acceso_enr59k`](https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_componente_de_acceso_enr59k)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 749
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_componente_de_acceso_enr59k/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_infospie_layer_componente_de_acceso_enr59k) (`https://archive.org/details/geodatosbolivia_minplanifica_infospie_layer_componente_de_acceso_enr59k`).
[^metadata]: Metadatos de infospie:layer_componente_de_acceso_enr59k en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_componente_de_acceso_enr59k/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/infospie_layer_componente_de_acceso_enr59k/datapackage.json`).
