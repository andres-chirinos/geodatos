---
type: "Dataset"
title: "Plan Director Cuenca Río San Pedro - Municipios"
description: "Limite de municipios de la cuenca del Río San Pedro"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_municipios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_municipios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrsp_municipios/metadata.json"
    title: "Metadatos de geonode:pdcrsp_municipios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrsp_municipios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río San Pedro - Municipios"
    alt_label:
      - "geonode:pdcrsp_municipios"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_municipios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_municipios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 383992
      sha256: "6ecc50d1510dedfb4f4577661902e46441875e2a7ec497d9a0efbf38f91bc621"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_municipios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1130122
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_municipios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 116010
      sha256: "4913946748a19aed6fb560058e2a0352e030bf6bfa03e421b2317b744f12477c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrsp_municipios/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrsp_municipios/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrsp_municipios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.004171, -19.245982, -65.164365, -17.683335]
---

# Plan Director Cuenca Río San Pedro - Municipios

Limite de municipios de la cuenca del Río San Pedro

## Ficha técnica

- **Capa original:** `geonode:pdcrsp_municipios`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_municipios`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_municipios)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-67.004171, -19.245982, -65.164365, -17.683335]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrsp_municipios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_municipios) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrsp_municipios`).
[^metadata]: Metadatos de geonode:pdcrsp_municipios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrsp_municipios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrsp_municipios/datapackage.json`).
