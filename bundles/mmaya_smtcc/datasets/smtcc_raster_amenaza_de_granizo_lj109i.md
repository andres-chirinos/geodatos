---
type: "Dataset"
title: "raster_amenaza_de_granizo_lj109i"
description: "Capa vectorial smtcc:raster_amenaza_de_granizo_lj109i de Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_granizo_lj109i"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_granizo_lj109i)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_granizo_lj109i/metadata.json"
    title: "Metadatos de smtcc:raster_amenaza_de_granizo_lj109i en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_granizo_lj109i/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "raster_amenaza_de_granizo_lj109i"
    alt_label:
      - "smtcc:raster_amenaza_de_granizo_lj109i"
      - "geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_granizo_lj109i"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_granizo_lj109i/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7711189
      sha256: "7fcb36604e337f150cea25bf0753cddc0ccc28dd384447e67b404220cb0f81cd"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_granizo_lj109i/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26878571
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_granizo_lj109i/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2075904
      sha256: "ac65b8fe970a26780437658de2e03ef117ddee5ac0f44e8d650324cfe5b75cec"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_granizo_lj109i/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_granizo_lj109i/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_granizo_lj109i/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# raster_amenaza_de_granizo_lj109i

Capa vectorial smtcc:raster_amenaza_de_granizo_lj109i de Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `smtcc:raster_amenaza_de_granizo_lj109i`[^metadata]
- **Fuente:** [Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)](../services/mmaya_smtcc.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_granizo_lj109i`](https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_granizo_lj109i)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2280
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_granizo_lj109i/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_granizo_lj109i) (`https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_granizo_lj109i`).
[^metadata]: Metadatos de smtcc:raster_amenaza_de_granizo_lj109i en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_granizo_lj109i/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_granizo_lj109i/datapackage.json`).
