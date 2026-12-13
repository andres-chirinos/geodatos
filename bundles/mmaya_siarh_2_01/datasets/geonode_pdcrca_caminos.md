---
type: "Dataset"
title: "Plan Director Cuenca Río Cachimayu – Caminos"
description: "PDCRCa (Plan Director de la Cuenca Río Cachimayu) Muestra la georreferenciación y la información relevante de Caminos en la cuenca del Plan Director de la Cuenca del Río Cachimayu."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrca_caminos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrca_caminos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrca_caminos/metadata.json"
    title: "Metadatos de geonode:pdcrca_caminos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrca_caminos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cachimayu – Caminos"
    alt_label:
      - "geonode:pdcrca_caminos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pdcrca_caminos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrca_caminos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1025032
      sha256: "4c78134114fe0c3110e2154d3508f88f5d22a1e5aadd41c0255868f5ec6524d8"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrca_caminos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3222370
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrca_caminos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 341433
      sha256: "be4088294bd2ee883d72ec97457d602444bcaf99c1e7b7e9a285ac74ccb42c7b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrca_caminos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrca_caminos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrca_caminos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.862502, -19.28326, -65.15929, -18.699493]
---

# Plan Director Cuenca Río Cachimayu – Caminos

PDCRCa (Plan Director de la Cuenca Río Cachimayu) Muestra la georreferenciación y la información relevante  de Caminos en la cuenca del Plan Director de la Cuenca del Río Cachimayu.

## Ficha técnica

- **Capa original:** `geonode:pdcrca_caminos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pdcrca_caminos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrca_caminos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4516
- **Extensión WGS84:** `[-65.862502, -19.28326, -65.15929, -18.699493]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrca_caminos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrca_caminos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrca_caminos`).
[^metadata]: Metadatos de geonode:pdcrca_caminos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrca_caminos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrca_caminos/datapackage.json`).
