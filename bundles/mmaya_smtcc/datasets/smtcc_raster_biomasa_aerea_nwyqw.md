---
type: "Dataset"
title: "raster_biomasa_aerea_nwyqw"
description: "Capa vectorial smtcc:raster_biomasa_aerea_nwyqw de Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_biomasa_aerea_nwyqw"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_smtcc_smtcc_raster_biomasa_aerea_nwyqw)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_biomasa_aerea_nwyqw/metadata.json"
    title: "Metadatos de smtcc:raster_biomasa_aerea_nwyqw en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_biomasa_aerea_nwyqw/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "raster_biomasa_aerea_nwyqw"
    alt_label:
      - "smtcc:raster_biomasa_aerea_nwyqw"
      - "geodatosbolivia_mmaya_smtcc_smtcc_raster_biomasa_aerea_nwyqw"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_biomasa_aerea_nwyqw/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 58756430
      sha256: "2b9f3c680ce6654a0c2e6753532a49c7f9580f5d272cbecc73e43c6fd815302d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_biomasa_aerea_nwyqw/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 290294955
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_biomasa_aerea_nwyqw/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47377930
      sha256: "e69c4a930d328cc108f0060cbdca3d45c7b6f8c267310315f7a05179b76b30e9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_biomasa_aerea_nwyqw/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_biomasa_aerea_nwyqw/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_biomasa_aerea_nwyqw/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.675037]
---

# raster_biomasa_aerea_nwyqw

Capa vectorial smtcc:raster_biomasa_aerea_nwyqw de Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `smtcc:raster_biomasa_aerea_nwyqw`[^metadata]
- **Fuente:** [Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)](../services/mmaya_smtcc.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_smtcc_smtcc_raster_biomasa_aerea_nwyqw`](https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_biomasa_aerea_nwyqw)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 345515
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.675037]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_biomasa_aerea_nwyqw/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_smtcc_smtcc_raster_biomasa_aerea_nwyqw) (`https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_biomasa_aerea_nwyqw`).
[^metadata]: Metadatos de smtcc:raster_biomasa_aerea_nwyqw en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_biomasa_aerea_nwyqw/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_biomasa_aerea_nwyqw/datapackage.json`).
