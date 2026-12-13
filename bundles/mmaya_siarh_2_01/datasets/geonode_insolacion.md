---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca – Insolación"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación de las estaciones y el registro de la cantidad de energía en forma de radiación que llega al lugar, en el marco del Plan Director de la Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_insolacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_insolacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_insolacion/metadata.json"
    title: "Metadatos de geonode:insolacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_insolacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca – Insolación"
    alt_label:
      - "geonode:insolacion"
      - "geodatosbolivia_mmaya_siarh_2_geonode_insolacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_insolacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5588
      sha256: "2854358d9787498f361d2024ea063bce668d60fc2e2492fdbf3cb7cbdc9e5498"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_insolacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7857
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_insolacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26668
      sha256: "4b6808484709abec9f63640f359888f0a024a1cf543c50e61680c35bd98b1a93"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_insolacion/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_insolacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_insolacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.685984, -17.353363, -68.009677, -15.365078]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca – Insolación

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación de las estaciones y el registro de   la cantidad de energía en forma de radiación que llega al lugar, en el marco del Plan Director de la Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:insolacion`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_insolacion`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_insolacion)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 17
- **Extensión WGS84:** `[-69.685984, -17.353363, -68.009677, -15.365078]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_insolacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_insolacion) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_insolacion`).
[^metadata]: Metadatos de geonode:insolacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_insolacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_insolacion/datapackage.json`).
