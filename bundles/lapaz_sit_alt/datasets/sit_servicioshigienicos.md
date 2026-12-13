---
type: "Dataset"
title: "Servicios Higienicos Municipales"
description: "Servicios Higienicos"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_servicioshigienicos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_servicioshigienicos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_servicioshigienicos/metadata.json"
    title: "Metadatos de sit:servicioshigienicos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_servicioshigienicos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Servicios Higienicos Municipales"
    alt_label:
      - "sit:servicioshigienicos"
      - "geodatosbolivia_lapaz_sit_alt_sit_servicioshigienicos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_servicioshigienicos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5640
      sha256: "3e5aa68aedfca2c70ef66d6477481c5906d02a9c22e224239f42faf1c5276f60"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_servicioshigienicos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12106
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_servicioshigienicos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18367
      sha256: "2bea3ee4349bb6eb9873f08466414e57cbfc15ca382c123250c0f05dde8e4e14"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_servicioshigienicos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_servicioshigienicos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_servicioshigienicos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.150458, -16.529576, -68.10657, -16.477177]
---

# Servicios Higienicos Municipales

Servicios Higienicos

## Ficha técnica

- **Capa original:** `sit:servicioshigienicos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_servicioshigienicos`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_servicioshigienicos)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 31
- **Extensión WGS84:** `[-68.150458, -16.529576, -68.10657, -16.477177]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_servicioshigienicos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_servicioshigienicos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_servicioshigienicos`).
[^metadata]: Metadatos de sit:servicioshigienicos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_servicioshigienicos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_servicioshigienicos/datapackage.json`).
