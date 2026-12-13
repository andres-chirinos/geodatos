---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Curvas de Nivel 20m"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la formación de curvas de nivel en la cuenca de rio pampa huari de intervalo cada 20 m."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_smooth_30_disolv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_smooth_30_disolv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_20_smooth_30_disolv/metadata.json"
    title: "Metadatos de geonode:curvas_20_smooth_30_disolv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_20_smooth_30_disolv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Curvas de Nivel 20m"
    alt_label:
      - "geonode:curvas_20_smooth_30_disolv"
      - "geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_smooth_30_disolv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_smooth_30_disolv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 60881554
      sha256: "ea8660f82593a7c0e436423896a8d8a9325e1106550d40d3b6135119833acd28"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_smooth_30_disolv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 122993977
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_smooth_30_disolv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6887896
      sha256: "1990eee8e70f573238188f957a83d763ff2d37084cb0bc7ec0802ab991bce979"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_20_smooth_30_disolv/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_20_smooth_30_disolv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_20_smooth_30_disolv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.189368, -19.736641, -65.637131, -19.292469]
---

# Plan Director Cuenca Río Pampa Huari – Curvas de Nivel 20m

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la formación de curvas de nivel en la cuenca de rio pampa huari de intervalo cada  20 m.

## Ficha técnica

- **Capa original:** `geonode:curvas_20_smooth_30_disolv`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_smooth_30_disolv`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_smooth_30_disolv)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 92
- **Extensión WGS84:** `[-66.189368, -19.736641, -65.637131, -19.292469]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_20_smooth_30_disolv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_smooth_30_disolv) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_smooth_30_disolv`).
[^metadata]: Metadatos de geonode:curvas_20_smooth_30_disolv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_20_smooth_30_disolv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_20_smooth_30_disolv/datapackage.json`).
