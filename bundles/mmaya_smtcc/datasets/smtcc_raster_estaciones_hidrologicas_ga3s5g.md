---
type: "Dataset"
title: "raster_estaciones_hidrologicas_ga3s5g"
description: "Capa vectorial smtcc:raster_estaciones_hidrologicas_ga3s5g de Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_estaciones_hidrologicas_ga3s5g"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_smtcc_smtcc_raster_estaciones_hidrologicas_ga3s5g)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_estaciones_hidrologicas_ga3s5g/metadata.json"
    title: "Metadatos de smtcc:raster_estaciones_hidrologicas_ga3s5g en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_estaciones_hidrologicas_ga3s5g/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "raster_estaciones_hidrologicas_ga3s5g"
    alt_label:
      - "smtcc:raster_estaciones_hidrologicas_ga3s5g"
      - "geodatosbolivia_mmaya_smtcc_smtcc_raster_estaciones_hidrologicas_ga3s5g"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_estaciones_hidrologicas_ga3s5g/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18276
      sha256: "876ecbc66e47a7cf406366c0b7e92281a06398757004c587676fc9c7142e8a8a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_estaciones_hidrologicas_ga3s5g/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 79648
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_estaciones_hidrologicas_ga3s5g/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29910
      sha256: "c48b6a6ce8a82abdf7be0300bb645146a1e873fd84b1aef98729990b9c89a5af"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_estaciones_hidrologicas_ga3s5g/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_estaciones_hidrologicas_ga3s5g/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_estaciones_hidrologicas_ga3s5g/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.576897, -21.809141, -62.775299, -10.537236]
---

# raster_estaciones_hidrologicas_ga3s5g

Capa vectorial smtcc:raster_estaciones_hidrologicas_ga3s5g de Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `smtcc:raster_estaciones_hidrologicas_ga3s5g`[^metadata]
- **Fuente:** [Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)](../services/mmaya_smtcc.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_smtcc_smtcc_raster_estaciones_hidrologicas_ga3s5g`](https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_estaciones_hidrologicas_ga3s5g)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 113
- **Extensión WGS84:** `[-69.576897, -21.809141, -62.775299, -10.537236]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_estaciones_hidrologicas_ga3s5g/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_smtcc_smtcc_raster_estaciones_hidrologicas_ga3s5g) (`https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_estaciones_hidrologicas_ga3s5g`).
[^metadata]: Metadatos de smtcc:raster_estaciones_hidrologicas_ga3s5g en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_estaciones_hidrologicas_ga3s5g/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_estaciones_hidrologicas_ga3s5g/datapackage.json`).
