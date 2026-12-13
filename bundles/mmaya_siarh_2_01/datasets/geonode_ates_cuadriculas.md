---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - ATEs Cuadriculas"
description: "PDCRPH (Plan Director de la Cuenca Río Pampa Huari). Muestra la georreferenciación e información relevante de las AutorizacionesTransitorias Especiales cuadriculas, en el marco del Plan Director de la Cuenca del Río Pampa Huari."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ates_cuadriculas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ates_cuadriculas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ates_cuadriculas/metadata.json"
    title: "Metadatos de geonode:ates_cuadriculas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ates_cuadriculas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari - ATEs Cuadriculas"
    alt_label:
      - "geonode:ates_cuadriculas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_ates_cuadriculas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ates_cuadriculas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12142
      sha256: "c8d84394cdb3d67715b6ceaa0f8ace83997abd8d0905aefa83ff80b0639af687"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ates_cuadriculas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28224
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ates_cuadriculas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37226
      sha256: "1ef83f2b0ec47e3c9a255c2bf9ec4caa97e1c581a6c722a561646d253879bbd9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ates_cuadriculas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ates_cuadriculas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ates_cuadriculas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.997473, -19.687877, -65.674074, -19.382178]
---

# Plan Director Cuenca Río Pampa Huari - ATEs Cuadriculas

PDCRPH (Plan Director de la Cuenca Río Pampa Huari). Muestra la georreferenciación e información relevante de las AutorizacionesTransitorias Especiales  cuadriculas, en el marco del Plan Director de la Cuenca del Río Pampa Huari.

## Ficha técnica

- **Capa original:** `geonode:ates_cuadriculas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_ates_cuadriculas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ates_cuadriculas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 45
- **Extensión WGS84:** `[-65.997473, -19.687877, -65.674074, -19.382178]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ates_cuadriculas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ates_cuadriculas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ates_cuadriculas`).
[^metadata]: Metadatos de geonode:ates_cuadriculas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ates_cuadriculas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ates_cuadriculas/datapackage.json`).
