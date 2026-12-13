---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Plegamiento Geologico"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante del plegamiento geologico, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_plegamientogeologico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_plegamientogeologico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_plegamientogeologico/metadata.json"
    title: "Metadatos de geonode:plegamientogeologico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_plegamientogeologico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Plegamiento Geologico"
    alt_label:
      - "geonode:plegamientogeologico"
      - "geodatosbolivia_mmaya_siarh_2_geonode_plegamientogeologico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_plegamientogeologico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23978
      sha256: "e4c832bc5ac1aa815365aa82cf50092d85788216938d7bc7d2aabcda8c3bf071"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_plegamientogeologico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 72574
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_plegamientogeologico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50393
      sha256: "4747f01b9dfbb3d8c320fa8cb03b46d8c5a91030219524cbeb52baeabce815cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_plegamientogeologico/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_plegamientogeologico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_plegamientogeologico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.165027, -17.017659, -68.102089, -16.007788]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Plegamiento Geologico

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante del plegamiento geologico, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:plegamientogeologico`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_plegamientogeologico`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_plegamientogeologico)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 167
- **Extensión WGS84:** `[-69.165027, -17.017659, -68.102089, -16.007788]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_plegamientogeologico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_plegamientogeologico) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_plegamientogeologico`).
[^metadata]: Metadatos de geonode:plegamientogeologico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_plegamientogeologico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_plegamientogeologico/datapackage.json`).
