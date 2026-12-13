---
type: "Dataset"
title: "Areas Protegidas Municipales"
description: "Areas Protegidas Municipales, OD 150/2023 SMAGER, SMP."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_areas_protegidas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_areas_protegidas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_areas_protegidas/metadata.json"
    title: "Metadatos de sit:areas_protegidas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_areas_protegidas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Areas Protegidas Municipales"
    alt_label:
      - "sit:areas_protegidas"
      - "geodatosbolivia_lapaz_sit_alt_sit_areas_protegidas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_areas_protegidas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 263816
      sha256: "4978db24c4aab3df7170e793627388074c3ca10b18bb930416d9d8b5d27cfba5"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_areas_protegidas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 916749
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_areas_protegidas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 64900
      sha256: "a54ac1a103ffa3eebbcd8c617f25d5a903f761c5383c2c5f71fb0d79bba8663f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_areas_protegidas/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_areas_protegidas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_areas_protegidas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165952, -16.590298, -67.932634, -16.262527]
---

# Areas Protegidas Municipales

Areas Protegidas Municipales, OD 150/2023 SMAGER, SMP.

## Ficha técnica

- **Capa original:** `sit:areas_protegidas`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_areas_protegidas`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_areas_protegidas)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-68.165952, -16.590298, -67.932634, -16.262527]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_areas_protegidas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_areas_protegidas) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_areas_protegidas`).
[^metadata]: Metadatos de sit:areas_protegidas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_areas_protegidas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_areas_protegidas/datapackage.json`).
