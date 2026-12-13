---
type: "Dataset"
title: "plazas parques"
description: "Capa vectorial sit:plazasparques de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_plazasparques"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_plazasparques)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plazasparques/metadata.json"
    title: "Metadatos de sit:plazasparques en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plazasparques/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "plazas parques"
    alt_label:
      - "sit:plazasparques"
      - "geodatosbolivia_lapaz_sit_alt_sit_plazasparques"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_plazasparques/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 49803
      sha256: "733df9b8229952de9ddb9eec52120b3ece032cacd791cbdcf35778d1e79d7cf1"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_plazasparques/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 292250
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_plazasparques/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 33906
      sha256: "d0aa59df5764c10f958b35b6fc4c65c03cbe1cde3eece3c3acb1989b9b05cd54"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plazasparques/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plazasparques/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plazasparques/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.167773, -16.590023, -67.669285, -15.767562]
---

# plazas parques

Capa vectorial sit:plazasparques de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:plazasparques`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_plazasparques`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_plazasparques)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 807
- **Extensión WGS84:** `[-68.167773, -16.590023, -67.669285, -15.767562]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plazasparques/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_plazasparques) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_plazasparques`).
[^metadata]: Metadatos de sit:plazasparques en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plazasparques/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_plazasparques/datapackage.json`).
