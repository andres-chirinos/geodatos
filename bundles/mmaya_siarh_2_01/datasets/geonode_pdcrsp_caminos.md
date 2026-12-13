---
type: "Dataset"
title: "Plan Director Cuenca Río San Pedro - Caminos"
description: "PDCRSP (Plan Director de la Cuenca Río San Pedro). Muestra la georreferenciación de la red vial en el área del Plan Director de la Cuenca del Río San Pedro."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_caminos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_caminos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrsp_caminos/metadata.json"
    title: "Metadatos de geonode:pdcrsp_caminos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrsp_caminos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río San Pedro - Caminos"
    alt_label:
      - "geonode:pdcrsp_caminos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_caminos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_caminos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2818724
      sha256: "aa04b2947954f0f3029137e8fdd378ca2f1a15a4d5f81c273acf58507b005a1a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_caminos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9225110
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_caminos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 929095
      sha256: "ce66350d9af8a98f5728bd72b5a2ae3ed8179a8d0b9755bf50a5186139fb95d3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrsp_caminos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrsp_caminos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrsp_caminos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.841608, -19.145537, -65.358681, -17.891495]
---

# Plan Director Cuenca Río San Pedro - Caminos

PDCRSP (Plan Director de la Cuenca Río San Pedro). Muestra la georreferenciación de la red vial en el área del Plan Director de la Cuenca del Río San Pedro.

## Ficha técnica

- **Capa original:** `geonode:pdcrsp_caminos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_caminos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_caminos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7256
- **Extensión WGS84:** `[-66.841608, -19.145537, -65.358681, -17.891495]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrsp_caminos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_caminos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_caminos`).
[^metadata]: Metadatos de geonode:pdcrsp_caminos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrsp_caminos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrsp_caminos/datapackage.json`).
