---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca – Evaporación"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación y la información relevante de evaporacion registrada por las estaciones en los diferntes meses del año, en el marco del Plan Director de la Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_evaporacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_evaporacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_evaporacion/metadata.json"
    title: "Metadatos de geonode:evaporacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_evaporacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca – Evaporación"
    alt_label:
      - "geonode:evaporacion"
      - "geodatosbolivia_mmaya_siarh_2_geonode_evaporacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_evaporacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5766
      sha256: "75efb2b8d15e0219d29364366e2f899e73339fa4d2bb5b061cb30d152eea8fd6"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_evaporacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8498
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_evaporacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24005
      sha256: "2ae8ef5568ff38b5ee14ef086e0caf4ef7f541da224f0034b02c9f8fc06d164c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_evaporacion/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_evaporacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_evaporacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.685984, -17.353363, -68.018333, -15.365078]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca – Evaporación

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación y la información relevante de evaporacion registrada por las estaciones en los diferntes meses del año, en el marco del Plan Director de la Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:evaporacion`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_evaporacion`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_evaporacion)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-69.685984, -17.353363, -68.018333, -15.365078]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_evaporacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_evaporacion) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_evaporacion`).
[^metadata]: Metadatos de geonode:evaporacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_evaporacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_evaporacion/datapackage.json`).
