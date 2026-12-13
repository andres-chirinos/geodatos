---
type: "Dataset"
title: "colegios"
description: "Capa vectorial pnot:colegios de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_minplanifica_pnot_colegios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_colegios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_colegios/metadata.json"
    title: "Metadatos de pnot:colegios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_colegios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "colegios"
    alt_label:
      - "pnot:colegios"
      - "geodatosbolivia_minplanifica_pnot_colegios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_colegios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 667934
      sha256: "931d003246f7b88b783d54b6f13a9d03bbce92ed3c13ecc1434a2e2d37a7cc69"
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_colegios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6085082
    - ref: "https://archive.org/download/geodatosbolivia_minplanifica_pnot_colegios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 308601
      sha256: "4a0e05027bf39ab3abf74deb2d3071b8fdca376071af9ea6b45c3b61dfcbf002"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_colegios/collection.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_colegios/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoserver del Ministerio de Planificación del Desarollo"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_colegios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564774, -22.851732, -57.705265, -10.032903]
---

# colegios

Capa vectorial pnot:colegios de Geoserver del Ministerio de Planificación del Desarollo archivada en Archive.org.

## Ficha técnica

- **Capa original:** `pnot:colegios`[^metadata]
- **Fuente:** [Geoserver del Ministerio de Planificación del Desarollo](../services/minplanifica.md)
- **Ítem Archive.org:** [`geodatosbolivia_minplanifica_pnot_colegios`](https://archive.org/details/geodatosbolivia_minplanifica_pnot_colegios)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15986
- **Extensión WGS84:** `[-69.564774, -22.851732, -57.705265, -10.032903]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_colegios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_minplanifica_pnot_colegios) (`https://archive.org/details/geodatosbolivia_minplanifica_pnot_colegios`).
[^metadata]: Metadatos de pnot:colegios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_colegios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/minplanifica/pnot_colegios/datapackage.json`).
