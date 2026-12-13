---
type: "Dataset"
title: "violencia_familiar_investigacion"
description: "Capa vectorial geonode:violencia_familiar_investigacion de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_violencia_familiar_investigacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_violencia_familiar_investigacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_violencia_familiar_investigacion/metadata.json"
    title: "Metadatos de geonode:violencia_familiar_investigacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_violencia_familiar_investigacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "violencia_familiar_investigacion"
    alt_label:
      - "geonode:violencia_familiar_investigacion"
      - "geodatosbolivia_presidencia_geobolivia_geonode_violencia_familiar_investigacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_violencia_familiar_investigacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 474095
      sha256: "c3a1f6d61d26d1f330160aacd0dd808f358ce7b61cc052e2884aa9375650327e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_violencia_familiar_investigacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5816345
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_violencia_familiar_investigacion/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_violencia_familiar_investigacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_violencia_familiar_investigacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.29375, -17.933282, -63.018459, -16.251024]
---

# violencia_familiar_investigacion

Capa vectorial geonode:violencia_familiar_investigacion de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:violencia_familiar_investigacion`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_violencia_familiar_investigacion`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_violencia_familiar_investigacion)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 17836
- **Extensión WGS84:** `[-68.29375, -17.933282, -63.018459, -16.251024]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_violencia_familiar_investigacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_violencia_familiar_investigacion) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_violencia_familiar_investigacion`).
[^metadata]: Metadatos de geonode:violencia_familiar_investigacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_violencia_familiar_investigacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_violencia_familiar_investigacion/datapackage.json`).
