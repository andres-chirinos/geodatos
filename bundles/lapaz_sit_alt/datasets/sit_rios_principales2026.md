---
type: "Dataset"
title: "Rios principales 2026"
description: "Mapa Hidrográfico del Municipio de La Paz 2026, R.E. N° 0227/2026, SMRGV."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rios_principales2026"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_rios_principales2026)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rios_principales2026/metadata.json"
    title: "Metadatos de sit:rios_principales2026 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rios_principales2026/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rios principales 2026"
    alt_label:
      - "sit:rios_principales2026"
      - "geodatosbolivia_lapaz_sit_alt_sit_rios_principales2026"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rios_principales2026/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 81749
      sha256: "cf65d1fa43b5875e72b48b020fdc27baa6f83d2e152aff1f303ede35e53ff283"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rios_principales2026/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 219829
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rios_principales2026/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46038
      sha256: "dff35e6a0c45b8decc360667441998f9899a5cae135cdb677b6019eff457697e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rios_principales2026/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rios_principales2026/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rios_principales2026/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.153048, -16.618346, -68.027178, -16.315771]
---

# Rios principales 2026

Mapa Hidrográfico del Municipio de La Paz 2026, R.E. N° 0227/2026, SMRGV.

## Ficha técnica

- **Capa original:** `sit:rios_principales2026`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_rios_principales2026`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rios_principales2026)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 60
- **Extensión WGS84:** `[-68.153048, -16.618346, -68.027178, -16.315771]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rios_principales2026/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_rios_principales2026) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rios_principales2026`).
[^metadata]: Metadatos de sit:rios_principales2026 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rios_principales2026/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rios_principales2026/datapackage.json`).
