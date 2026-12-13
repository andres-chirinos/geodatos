---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Vegetación"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari). Muestra las unidades de vegetación de la cuenca del rio Pampa Huari adaptado del Plan Departamental de Ordenamiento territorial de Potosí 2016-2035, elaborado en base a Navarro 2009 y complementado con trabajo de gabinete sobre imágenes satelital…"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_vegetacion2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_vegetacion2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion2/metadata.json"
    title: "Metadatos de geonode:vegetacion2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Vegetación"
    alt_label:
      - "geonode:vegetacion2"
      - "geodatosbolivia_mmaya_siarh_2_geonode_vegetacion2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_vegetacion2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 75757723
      sha256: "10a5bbdfcc1e33599e04809058f06d23965a277294ce5cae8bebfa5cceeb63ef"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_vegetacion2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 309283364
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_vegetacion2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39116644
      sha256: "d7b037e1be212f5808070ae06c941c32128eb5c87e55e394434ff254f4dc9052"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion2/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187831, -19.734871, -65.639001, -19.294258]
---

# Plan Director Cuenca Río Pampa Huari – Vegetación

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari). Muestra las unidades de vegetación de la cuenca del rio Pampa Huari adaptado del Plan Departamental de Ordenamiento territorial de Potosí 2016-2035, elaborado en base a Navarro 2009 y complementado con trabajo de gabinete sobre imágenes satelitales descargado de la plataforma SAS Planet 2015.

## Ficha técnica

- **Capa original:** `geonode:vegetacion2`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_vegetacion2`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_vegetacion2)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 617687
- **Extensión WGS84:** `[-66.187831, -19.734871, -65.639001, -19.294258]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_vegetacion2) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_vegetacion2`).
[^metadata]: Metadatos de geonode:vegetacion2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_vegetacion2/datapackage.json`).
