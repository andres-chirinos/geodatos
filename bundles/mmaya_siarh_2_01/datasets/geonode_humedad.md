---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca – Humedad"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación y la información relevante de de la humedad registrada en los diferntes meses del año por las estaciones que se encuentran, en el marco del Plan Director de la Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_humedad"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_humedad)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_humedad/metadata.json"
    title: "Metadatos de geonode:humedad en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_humedad/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca – Humedad"
    alt_label:
      - "geonode:humedad"
      - "geodatosbolivia_mmaya_siarh_2_geonode_humedad"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_humedad/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6348
      sha256: "84bf3327639f9776e91a472cd16d566517846529e1b691cc707e6c0ee6704276"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_humedad/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9412
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_humedad/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25892
      sha256: "41b6d232722aeac7b72b2468db9ec142295568753c04dbaf9d865e51759a9604"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_humedad/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_humedad/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_humedad/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.730029, -17.353363, -67.698624, -15.526667]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca – Humedad

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación y la información relevante de de la humedad registrada en los diferntes meses del año por las estaciones que se encuentran, en el marco del Plan Director de la Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:humedad`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_humedad`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_humedad)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-69.730029, -17.353363, -67.698624, -15.526667]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_humedad/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_humedad) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_humedad`).
[^metadata]: Metadatos de geonode:humedad en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_humedad/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_humedad/datapackage.json`).
