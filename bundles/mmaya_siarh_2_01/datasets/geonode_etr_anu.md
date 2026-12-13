---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Evapotranspiración Real Media Anual"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las variaciones meteorológicas de la evapotranspiración real media anual en la cuenca del rio pampa Huari, elaborado en base a datos disponibles de SENAMHI 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_etr_anu"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_etr_anu)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_etr_anu/metadata.json"
    title: "Metadatos de geonode:etr_anu en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_etr_anu/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Evapotranspiración Real Media Anual"
    alt_label:
      - "geonode:etr_anu"
      - "geodatosbolivia_mmaya_siarh_2_geonode_etr_anu"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_etr_anu/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 43261
      sha256: "dbf9d718579202dd160010ff6e09c79e3e9402c5571eacedd929267983a299ac"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_etr_anu/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 149991
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_etr_anu/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 56212
      sha256: "b01a8f2c0e2b6c7768073cc07997ad802f3b059ab7b31f92550af3ebf51b18da"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_etr_anu/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_etr_anu/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_etr_anu/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187768, -19.734885, -65.639034, -19.294266]
---

# Plan Director Cuenca Río Pampa Huari – Evapotranspiración Real Media Anual

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las variaciones meteorológicas de la evapotranspiración real media anual en la cuenca del rio pampa Huari, elaborado en base a datos disponibles de SENAMHI 2017.

## Ficha técnica

- **Capa original:** `geonode:etr_anu`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_etr_anu`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_etr_anu)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-66.187768, -19.734885, -65.639034, -19.294266]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_etr_anu/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_etr_anu) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_etr_anu`).
[^metadata]: Metadatos de geonode:etr_anu en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_etr_anu/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_etr_anu/datapackage.json`).
