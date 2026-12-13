---
type: "Dataset"
title: "Riego_PreInv_30_05_2018"
description: "Capa vectorial ppbr:Riego_PreInv_30_05_2018 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mdryt_observatorioagro"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_riego_preinv_30_05_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_riego_preinv_30_05_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_riego_preinv_30_05_2018/metadata.json"
    title: "Metadatos de ppbr:Riego_PreInv_30_05_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_riego_preinv_30_05_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riego_PreInv_30_05_2018"
    alt_label:
      - "ppbr:Riego_PreInv_30_05_2018"
      - "geodatosbolivia_mdryt_observatorioagro_ppbr_riego_preinv_30_05_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_riego_preinv_30_05_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 44925
      sha256: "d9e81a9c384a305e6e4d42800a835b4e46487078db3080336fb713d06f319b91"
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_riego_preinv_30_05_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 245665
    - ref: "https://archive.org/download/geodatosbolivia_mdryt_observatorioagro_ppbr_riego_preinv_30_05_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47299
      sha256: "6e69262f492477f0bdfb005ce4f8fe38f6aeeb02ac0829704f4cec91eb08312e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mdryt_observatorioagro.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_riego_preinv_30_05_2018/collection.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_riego_preinv_30_05_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_riego_preinv_30_05_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.251078, -22.772218, -59.755981, -13.757061]
---

# Riego_PreInv_30_05_2018

Capa vectorial ppbr:Riego_PreInv_30_05_2018 de Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ppbr:Riego_PreInv_30_05_2018`[^metadata]
- **Fuente:** [Geovisor del Observatorio Agroambiental y Productivo del Ministerio de Desarrollo Rural y Tierras (MDRyT)](../services/mdryt_observatorioagro.md)
- **Ítem Archive.org:** [`geodatosbolivia_mdryt_observatorioagro_ppbr_riego_preinv_30_05_2018`](https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_riego_preinv_30_05_2018)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 358
- **Extensión WGS84:** `[-69.251078, -22.772218, -59.755981, -13.757061]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_riego_preinv_30_05_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mdryt_observatorioagro_ppbr_riego_preinv_30_05_2018) (`https://archive.org/details/geodatosbolivia_mdryt_observatorioagro_ppbr_riego_preinv_30_05_2018`).
[^metadata]: Metadatos de ppbr:Riego_PreInv_30_05_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_riego_preinv_30_05_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mdryt_observatorioagro/ppbr_riego_preinv_30_05_2018/datapackage.json`).
