---
type: "Dataset"
title: "agu_cue_pla"
description: "Capa vectorial geonode:agu_cue_pla de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_agu_cue_pla"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_agu_cue_pla)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_cue_pla/metadata.json"
    title: "Metadatos de geonode:agu_cue_pla en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_cue_pla/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "agu_cue_pla"
    alt_label:
      - "geonode:agu_cue_pla"
      - "geodatosbolivia_presidencia_geobolivia_geonode_agu_cue_pla"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_agu_cue_pla/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8034519
      sha256: "114feb85501d2456626e023c7e5ac9044cbc965ced259ba3934b60e3068ca19e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_agu_cue_pla/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17763868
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_cue_pla/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_cue_pla/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_cue_pla/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.118759, -20.231673, -66.344683, -14.057225]
---

# agu_cue_pla

Capa vectorial geonode:agu_cue_pla de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:agu_cue_pla`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_agu_cue_pla`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_agu_cue_pla)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-71.118759, -20.231673, -66.344683, -14.057225]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_cue_pla/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_agu_cue_pla) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_agu_cue_pla`).
[^metadata]: Metadatos de geonode:agu_cue_pla en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_cue_pla/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_cue_pla/datapackage.json`).
