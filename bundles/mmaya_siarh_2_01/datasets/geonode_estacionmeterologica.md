---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca – Estaciones Meterologicas"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación y la información relevante de las estaciones meteorologicas, en el marco del Plan Director de la Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estacionmeterologica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estacionmeterologica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estacionmeterologica/metadata.json"
    title: "Metadatos de geonode:estacionmeterologica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estacionmeterologica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca – Estaciones Meterologicas"
    alt_label:
      - "geonode:estacionmeterologica"
      - "geodatosbolivia_mmaya_siarh_2_geonode_estacionmeterologica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estacionmeterologica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8726
      sha256: "cf5c496f4b62a34f7b1203b97fa16508e7ad7d5fb8211e4c24dbb6d51358cd3c"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estacionmeterologica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29534
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estacionmeterologica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28630
      sha256: "f252bfd290d4bcd9039d5826812e75a7332f1b9a8a3ad14b5b6e84a2719505b2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estacionmeterologica/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estacionmeterologica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estacionmeterologica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.148333, -16.966667, -68.116667, -16.016389]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca – Estaciones Meterologicas

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación y la información relevante de las estaciones meteorologicas, en el marco del Plan Director de la Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:estacionmeterologica`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_estacionmeterologica`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estacionmeterologica)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 83
- **Extensión WGS84:** `[-69.148333, -16.966667, -68.116667, -16.016389]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estacionmeterologica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estacionmeterologica) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estacionmeterologica`).
[^metadata]: Metadatos de geonode:estacionmeterologica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estacionmeterologica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estacionmeterologica/datapackage.json`).
