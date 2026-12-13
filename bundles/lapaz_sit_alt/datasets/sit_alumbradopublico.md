---
type: "Dataset"
title: "Alumbrado Publico"
description: "Alumbrado público, luminarias."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_alumbradopublico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_alumbradopublico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_alumbradopublico/metadata.json"
    title: "Metadatos de sit:AlumbradoPublico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_alumbradopublico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Alumbrado Publico"
    alt_label:
      - "sit:AlumbradoPublico"
      - "geodatosbolivia_lapaz_sit_alt_sit_alumbradopublico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_alumbradopublico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3048065
      sha256: "ec682721078de9e31946759b5a13664bed587e04f1bea930dbcedacfd969c45d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_alumbradopublico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29676796
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_alumbradopublico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 496961
      sha256: "34ca8e192aba02c4f733fbac65efc29358b3addf567e1f110fe2f975beb035bd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_alumbradopublico/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_alumbradopublico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_alumbradopublico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.171639, -16.610602, -67.661587, -15.666984]
---

# Alumbrado Publico

Alumbrado público, luminarias.

## Ficha técnica

- **Capa original:** `sit:AlumbradoPublico`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_alumbradopublico`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_alumbradopublico)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 62571
- **Extensión WGS84:** `[-68.171639, -16.610602, -67.661587, -15.666984]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_alumbradopublico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_alumbradopublico) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_alumbradopublico`).
[^metadata]: Metadatos de sit:AlumbradoPublico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_alumbradopublico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_alumbradopublico/datapackage.json`).
