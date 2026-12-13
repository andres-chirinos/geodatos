---
type: "Dataset"
title: "Desarrollo Infantil Temprano (24-59m) – EDSA 2023"
description: "El Índice de Desarrollo Infantil Temprano (IDIT) es un indicador que mide el nivel de desarrollo adecuado en niñas y niños entre los 24 a 59 meses de edad, considerando las dimensiones de salud, aprendizaje y bienestar psicosocial."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "ine_idg"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_ine_idg_edsa_2023_desarrollo_infantil_temprano_24_59m_edsa_2023"
    title: "Ítem archivado en Archive.org (geodatosbolivia_ine_idg_edsa_2023_desarrollo_infantil_temprano_24_59m_edsa_2023)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/edsa_2023_desarrollo_infantil_temprano_24_59m_edsa_2023/metadata.json"
    title: "Metadatos de EDSA_2023:Desarrollo Infantil Temprano (24-59m) – EDSA 2023 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/edsa_2023_desarrollo_infantil_temprano_24_59m_edsa_2023/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Desarrollo Infantil Temprano (24-59m) – EDSA 2023"
    alt_label:
      - "EDSA_2023:Desarrollo Infantil Temprano (24-59m) – EDSA 2023"
      - "geodatosbolivia_ine_idg_edsa_2023_desarrollo_infantil_temprano_24_59m_edsa_2023"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_edsa_2023_desarrollo_infantil_temprano_24_59m_edsa_2023/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2720248
      sha256: "3f54ce3b1d2a50dff132bede3f8488b857bd3b2f8188aff3dd502b4fb5478504"
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_edsa_2023_desarrollo_infantil_temprano_24_59m_edsa_2023/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7479802
    - ref: "https://archive.org/download/geodatosbolivia_ine_idg_edsa_2023_desarrollo_infantil_temprano_24_59m_edsa_2023/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 353417
      sha256: "1fcfa68f244689f3da4a162168d78577736e7577e8f40ad87afd617e51e4e60e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/ine_idg.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/edsa_2023_desarrollo_infantil_temprano_24_59m_edsa_2023/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/edsa_2023_desarrollo_infantil_temprano_24_59m_edsa_2023/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Geoestadísticos del INE"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/edsa_2023_desarrollo_infantil_temprano_24_59m_edsa_2023/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Desarrollo Infantil Temprano (24-59m) – EDSA 2023

El Índice de Desarrollo Infantil Temprano  (IDIT) es un indicador que mide el nivel de desarrollo adecuado en niñas y  niños entre los 24 a 59 meses de edad, considerando las dimensiones de salud, aprendizaje y bienestar psicosocial.

## Ficha técnica

- **Capa original:** `EDSA_2023:Desarrollo Infantil Temprano (24-59m) – EDSA 2023`[^metadata]
- **Fuente:** [Infraestructura de Datos Geoestadísticos del INE](../services/ine_idg.md)
- **Ítem Archive.org:** [`geodatosbolivia_ine_idg_edsa_2023_desarrollo_infantil_temprano_24_59m_edsa_2023`](https://archive.org/details/geodatosbolivia_ine_idg_edsa_2023_desarrollo_infantil_temprano_24_59m_edsa_2023)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/edsa_2023_desarrollo_infantil_temprano_24_59m_edsa_2023/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_ine_idg_edsa_2023_desarrollo_infantil_temprano_24_59m_edsa_2023) (`https://archive.org/details/geodatosbolivia_ine_idg_edsa_2023_desarrollo_infantil_temprano_24_59m_edsa_2023`).
[^metadata]: Metadatos de EDSA_2023:Desarrollo Infantil Temprano (24-59m) – EDSA 2023 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/edsa_2023_desarrollo_infantil_temprano_24_59m_edsa_2023/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/ine_idg/edsa_2023_desarrollo_infantil_temprano_24_59m_edsa_2023/datapackage.json`).
