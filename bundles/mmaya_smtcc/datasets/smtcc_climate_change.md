---
type: "Dataset"
title: "climate_change"
description: "Capa vectorial smtcc:climate_change de Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_smtcc"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_climate_change"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_smtcc_smtcc_climate_change)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_climate_change/metadata.json"
    title: "Metadatos de smtcc:climate_change en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_climate_change/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "climate_change"
    alt_label:
      - "smtcc:climate_change"
      - "geodatosbolivia_mmaya_smtcc_smtcc_climate_change"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_climate_change/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6274471
      sha256: "10e7d6e83c0e84cd577c5e2336a4656d6f82f22d960339f3446bc19ce2b24c0e"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_climate_change/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20535917
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_climate_change/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1344202
      sha256: "5b38d51dbe501c308e56549ea2d7e1051b93da4254063fdd9a36f00c7839627e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_smtcc.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_climate_change/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_climate_change/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_climate_change/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# climate_change

Capa vectorial smtcc:climate_change de Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `smtcc:climate_change`[^metadata]
- **Fuente:** [Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)](../services/mmaya_smtcc.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_smtcc_smtcc_climate_change`](https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_climate_change)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 339
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_climate_change/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_smtcc_smtcc_climate_change) (`https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_climate_change`).
[^metadata]: Metadatos de smtcc:climate_change en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_climate_change/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_climate_change/datapackage.json`).
