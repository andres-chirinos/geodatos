---
type: "Dataset"
title: "raster_amenaza_de_inundacione_v06fp"
description: "Capa vectorial smtcc:raster_amenaza_de_inundacione_v06fp de Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_inundacione_v06fp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_inundacione_v06fp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_inundacione_v06fp/metadata.json"
    title: "Metadatos de smtcc:raster_amenaza_de_inundacione_v06fp en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_inundacione_v06fp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "raster_amenaza_de_inundacione_v06fp"
    alt_label:
      - "smtcc:raster_amenaza_de_inundacione_v06fp"
      - "geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_inundacione_v06fp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_inundacione_v06fp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8958342
      sha256: "245361ed3ad5d719b8e207a0f847af0ce677d54cc7295f99f7e05df5c6c75b7d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_inundacione_v06fp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 37616179
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_inundacione_v06fp/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3683046
      sha256: "bf0f16759c18abd34f2a544e9feb31281efd480f5d083e40b8e3fe8d91af2346"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_inundacione_v06fp/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_inundacione_v06fp/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_inundacione_v06fp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.653406]
---

# raster_amenaza_de_inundacione_v06fp

Capa vectorial smtcc:raster_amenaza_de_inundacione_v06fp de Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `smtcc:raster_amenaza_de_inundacione_v06fp`[^metadata]
- **Fuente:** [Sistema de Monitoreo de La Madre Tierra y Cambio Climático del Ministerio de Medio Ambiente y Agua (MMAyA)](../services/mmaya_smtcc.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_inundacione_v06fp`](https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_inundacione_v06fp)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8151
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.653406]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_inundacione_v06fp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_inundacione_v06fp) (`https://archive.org/details/geodatosbolivia_mmaya_smtcc_smtcc_raster_amenaza_de_inundacione_v06fp`).
[^metadata]: Metadatos de smtcc:raster_amenaza_de_inundacione_v06fp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_inundacione_v06fp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_smtcc/smtcc_raster_amenaza_de_inundacione_v06fp/datapackage.json`).
