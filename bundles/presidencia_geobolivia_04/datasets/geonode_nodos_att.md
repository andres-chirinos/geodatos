---
type: "Dataset"
title: "Red de Enlaces de Microondas_ 2018"
description: "Información geográfica que establece la Red de Enlaces de Microondas (Nodos) de los Operadores que brindan dicho servicio en el Estado Plurinacional de Bolivia. Información obtenida de la Autoridad de Regulación y Fiscalización de Telecomunicaciones y Transportes - ATT."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nodos_att"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_nodos_att)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nodos_att/metadata.json"
    title: "Metadatos de geonode:nodos_att en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nodos_att/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red de Enlaces de Microondas_ 2018"
    alt_label:
      - "geonode:nodos_att"
      - "geodatosbolivia_presidencia_geobolivia_geonode_nodos_att"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nodos_att/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 134858
      sha256: "44484f2b4afac7d503da7df1f00010c9514e7150648ce6f9c3f792201ce860a2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nodos_att/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 892240
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nodos_att/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71288
      sha256: "bf91c505859d7ad200ec3bb506e400e465ef9bd3c897b794d81e6d4945b901b9"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nodos_att/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nodos_att/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nodos_att/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4447, -22.738853, -57.651083, -10.779083]
---

# Red de Enlaces de Microondas_ 2018

Información geográfica que establece la Red de Enlaces de Microondas (Nodos) de los Operadores que brindan dicho servicio en el Estado Plurinacional de Bolivia. Información obtenida de la Autoridad de Regulación y Fiscalización de Telecomunicaciones y Transportes - ATT.

## Ficha técnica

- **Capa original:** `geonode:nodos_att`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_nodos_att`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nodos_att)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4216
- **Extensión WGS84:** `[-69.4447, -22.738853, -57.651083, -10.779083]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nodos_att/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_nodos_att) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nodos_att`).
[^metadata]: Metadatos de geonode:nodos_att en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nodos_att/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nodos_att/datapackage.json`).
