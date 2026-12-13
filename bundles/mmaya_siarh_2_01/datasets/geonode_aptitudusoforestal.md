---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Aptitud Uso Forestal"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de la aptitud uso forestal, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aptitudusoforestal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aptitudusoforestal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudusoforestal/metadata.json"
    title: "Metadatos de geonode:aptitudusoforestal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudusoforestal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Aptitud Uso Forestal"
    alt_label:
      - "geonode:aptitudusoforestal"
      - "geodatosbolivia_mmaya_siarh_2_geonode_aptitudusoforestal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aptitudusoforestal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1926099
      sha256: "35fe96b74148fbb067e17218394ada2f73ac9d774e25ae55d48c3daf327ef36c"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aptitudusoforestal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6364623
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aptitudusoforestal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 841468
      sha256: "a0f2111178484c7b6ef435a3dd57e38a1e24bbff6998a40d2f9f800f8b06a26f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudusoforestal/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudusoforestal/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudusoforestal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231266, -17.059176, -68.063673, -15.954724]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Aptitud Uso Forestal

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de la aptitud uso forestal, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:aptitudusoforestal`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_aptitudusoforestal`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aptitudusoforestal)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-69.231266, -17.059176, -68.063673, -15.954724]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudusoforestal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aptitudusoforestal) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aptitudusoforestal`).
[^metadata]: Metadatos de geonode:aptitudusoforestal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudusoforestal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudusoforestal/datapackage.json`).
