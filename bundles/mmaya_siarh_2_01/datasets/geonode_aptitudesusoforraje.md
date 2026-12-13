---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Aptitudes Uso Forraje"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de aptitudes uso forraje, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusoforraje"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusoforraje)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudesusoforraje/metadata.json"
    title: "Metadatos de geonode:aptitudesusoforraje en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudesusoforraje/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Aptitudes Uso Forraje"
    alt_label:
      - "geonode:aptitudesusoforraje"
      - "geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusoforraje"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusoforraje/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3128237
      sha256: "f8a716d29c90f35dcc3cb6e73b2ef2b4ab67cc0bdde19bb560c15c417f198bac"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusoforraje/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9208455
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusoforraje/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1224147
      sha256: "ccd4822fe9536e2eca3ca2c1e6c8830fac508670e448377ff6cbcc0c6726abe2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudesusoforraje/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudesusoforraje/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudesusoforraje/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231266, -17.059176, -68.063673, -15.954724]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Aptitudes Uso Forraje

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de aptitudes uso forraje, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:aptitudesusoforraje`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusoforraje`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusoforraje)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-69.231266, -17.059176, -68.063673, -15.954724]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudesusoforraje/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusoforraje) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aptitudesusoforraje`).
[^metadata]: Metadatos de geonode:aptitudesusoforraje en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudesusoforraje/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aptitudesusoforraje/datapackage.json`).
