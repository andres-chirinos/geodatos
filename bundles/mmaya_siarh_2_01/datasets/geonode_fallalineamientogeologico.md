---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Falla Geologica"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante delas fallas geologicas, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fallalineamientogeologico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_fallalineamientogeologico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fallalineamientogeologico/metadata.json"
    title: "Metadatos de geonode:fallalineamientogeologico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fallalineamientogeologico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Falla Geologica"
    alt_label:
      - "geonode:fallalineamientogeologico"
      - "geodatosbolivia_mmaya_siarh_2_geonode_fallalineamientogeologico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fallalineamientogeologico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 48680
      sha256: "76c239138b62bc5720dd8cdea08826dcb4461673c430502c26c6def33733844d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fallalineamientogeologico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 154054
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fallalineamientogeologico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 68674
      sha256: "60a65972ae1b62611c4b5b7eb3298fa5963d36440abb38d04981694d9bda55d3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fallalineamientogeologico/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fallalineamientogeologico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fallalineamientogeologico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.17393, -17.011728, -68.089856, -16.011082]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Falla Geologica

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante delas fallas geologicas, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:fallalineamientogeologico`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_fallalineamientogeologico`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fallalineamientogeologico)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 300
- **Extensión WGS84:** `[-69.17393, -17.011728, -68.089856, -16.011082]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fallalineamientogeologico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_fallalineamientogeologico) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fallalineamientogeologico`).
[^metadata]: Metadatos de geonode:fallalineamientogeologico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fallalineamientogeologico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fallalineamientogeologico/datapackage.json`).
