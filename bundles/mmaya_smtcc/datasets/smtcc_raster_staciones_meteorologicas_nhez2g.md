---
type: "Dataset"
title: "raster_staciones_meteorologicas_nhez2g"
description: "Capa vectorial smtcc:raster_staciones_meteorologicas_nhez2g de Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_staciones_meteorologicas_nhez2g"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_smtcc_smtcc_raster_staciones_meteorologicas_nhez2g)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_staciones_meteorologicas_nhez2g/metadata.json"
    title: "Metadatos de smtcc:raster_staciones_meteorologicas_nhez2g en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_staciones_meteorologicas_nhez2g/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "raster_staciones_meteorologicas_nhez2g"
    alt_label:
      - "smtcc:raster_staciones_meteorologicas_nhez2g"
      - "geodatosbolivia_mmaya_smtcc_smtcc_raster_staciones_meteorologicas_nhez2g"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_staciones_meteorologicas_nhez2g/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 38365
      sha256: "ac15275e513e45c4019349794da03f537ba7bfb949d7b1dac96969911fd1e71a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_staciones_meteorologicas_nhez2g/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 230816
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_staciones_meteorologicas_nhez2g/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48261
      sha256: "acb685e7c758091a6820e403f815eca78d8bf2331aea6899b34f48b6c0ae3cb6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_staciones_meteorologicas_nhez2g/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_staciones_meteorologicas_nhez2g/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_staciones_meteorologicas_nhez2g/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.4864, -22.78611, -57.819167, -10.813773]
---

# raster_staciones_meteorologicas_nhez2g

Capa vectorial smtcc:raster_staciones_meteorologicas_nhez2g de Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `smtcc:raster_staciones_meteorologicas_nhez2g`[^metadata]
- **Fuente:** [Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)](../services/mmaya_smtcc.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_smtcc_smtcc_raster_staciones_meteorologicas_nhez2g`](https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_staciones_meteorologicas_nhez2g)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 404
- **Extensión WGS84:** `[-69.4864, -22.78611, -57.819167, -10.813773]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_staciones_meteorologicas_nhez2g/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_smtcc_smtcc_raster_staciones_meteorologicas_nhez2g) (`https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_staciones_meteorologicas_nhez2g`).
[^metadata]: Metadatos de smtcc:raster_staciones_meteorologicas_nhez2g en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_staciones_meteorologicas_nhez2g/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_staciones_meteorologicas_nhez2g/datapackage.json`).
