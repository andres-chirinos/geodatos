---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní - Cobertura 2018"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la información relevante de la cobertura de la cuenca del año 2018, en el marco del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cobertura2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cobertura2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura2018/metadata.json"
    title: "Metadatos de geonode:cobertura2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní - Cobertura 2018"
    alt_label:
      - "geonode:cobertura2018"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cobertura2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cobertura2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27645297
      sha256: "0a299f2dda7af78ae9bdbc724fc14e77a0d4775fb819c0301c0ef8f143bb9962"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cobertura2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 40740230
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cobertura2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6645371
      sha256: "e3e1b3be38a12b296b1638456ea9873285f7da12586c10d9050f526c0c1e1c66"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura2018/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.488365, -18.554059, -63.466077, -15.970031]
---

# Plan Director Cuenca Río Yapacaní - Cobertura 2018

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la información relevante de la cobertura de la cuenca del año 2018, en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:cobertura2018`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cobertura2018`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cobertura2018)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-64.488365, -18.554059, -63.466077, -15.970031]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cobertura2018) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cobertura2018`).
[^metadata]: Metadatos de geonode:cobertura2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cobertura2018/datapackage.json`).
