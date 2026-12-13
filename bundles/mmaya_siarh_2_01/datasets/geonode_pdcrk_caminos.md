---
type: "Dataset"
title: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca – Caminos"
description: "PDCKyLMT - Caminos del área de intervención de la Cuenca Katari y Lago Menor del Titicaca, Información actualizada en base a imágenes Bing Maps del año 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrk_caminos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrk_caminos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrk_caminos/metadata.json"
    title: "Metadatos de geonode:pdcrk_caminos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrk_caminos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Katari y Lago Menor del Titicaca – Caminos"
    alt_label:
      - "geonode:pdcrk_caminos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pdcrk_caminos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrk_caminos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2740036
      sha256: "5a0b13a48ec31326c190bc30ae56ab27441735e9383239940fc7f8c1bbdda683"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrk_caminos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12287437
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrk_caminos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1590361
      sha256: "1933cb805f6653b030171cc428cda7840c132c3358ac34a5fb1a0d331e7f46d2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrk_caminos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrk_caminos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrk_caminos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.210322, -17.169543, -68.027378, -15.980979]
---

# Plan Director de la Cuenca Katari y Lago Menor del Titicaca – Caminos

PDCKyLMT - Caminos del área de intervención de la Cuenca Katari y Lago Menor del Titicaca, Información actualizada en base a imágenes Bing Maps del año 2016.

## Ficha técnica

- **Capa original:** `geonode:pdcrk_caminos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pdcrk_caminos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrk_caminos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26440
- **Extensión WGS84:** `[-69.210322, -17.169543, -68.027378, -15.980979]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrk_caminos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrk_caminos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrk_caminos`).
[^metadata]: Metadatos de geonode:pdcrk_caminos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrk_caminos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrk_caminos/datapackage.json`).
