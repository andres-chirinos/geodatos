---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Presas PERTT"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Cobertura de presas, elaborada en base a datos alfanuméricos y coordenadas del Programa de Rehabilitación de Tierras de Tarij PERTT."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_presas_pertt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_presas_pertt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_presas_pertt/metadata.json"
    title: "Metadatos de geonode:presas_pertt en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_presas_pertt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Presas PERTT"
    alt_label:
      - "geonode:presas_pertt"
      - "geodatosbolivia_mmaya_siarh_2_geonode_presas_pertt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_presas_pertt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5815
      sha256: "8edd45691dca18ac3269e39f472295190cc0af7a0a75640a41f649666d207640"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_presas_pertt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11456
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_presas_pertt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25631
      sha256: "e9b2533030ce466b66656631522772b4afaced7246d44c635fa430b1dc0142c7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_presas_pertt/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_presas_pertt/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_presas_pertt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.887967, -21.864429, -64.510196, -21.333548]
---

# Plan Director Cuenca Río Guadalquivir - Presas PERTT

PDCRGu (Plan Director de la Cuenca Río Guadalquivir).  Cobertura de presas, elaborada en base a datos alfanuméricos y coordenadas del Programa de Rehabilitación de Tierras de Tarij PERTT.

## Ficha técnica

- **Capa original:** `geonode:presas_pertt`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_presas_pertt`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_presas_pertt)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 25
- **Extensión WGS84:** `[-64.887967, -21.864429, -64.510196, -21.333548]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_presas_pertt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_presas_pertt) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_presas_pertt`).
[^metadata]: Metadatos de geonode:presas_pertt en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_presas_pertt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_presas_pertt/datapackage.json`).
