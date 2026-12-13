---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Degradacion Cobertura Vegetal"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la información relevante de la degradacionde la cobertura vegetal en la cuenca, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_degradacioncv_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_degradacioncv_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_degradacioncv_1/metadata.json"
    title: "Metadatos de geonode:degradacioncv_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_degradacioncv_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Degradacion Cobertura Vegetal"
    alt_label:
      - "geonode:degradacioncv_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_degradacioncv_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_degradacioncv_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3747621
      sha256: "a5d00c125804ed7a4030d73b50ab915662c8dc45af6061f69de319b4a1b29fca"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_degradacioncv_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8750664
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_degradacioncv_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1118321
      sha256: "bd6c81e70ccb49ad92039aa368a974ae511584008db41a00c3e81bd2bd4d5cfd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_degradacioncv_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_degradacioncv_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_degradacioncv_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.787784, -18.724006, -64.130233, -17.49108]
---

# Plan Director Cuenca Río Mizque - Degradacion Cobertura Vegetal

PDCRM (Plan Director de la Cuenca Río Mizque).  Muestra la información relevante de la degradacionde la cobertura vegetal en la cuenca,  en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:degradacioncv_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_degradacioncv_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_degradacioncv_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 10093
- **Extensión WGS84:** `[-65.787784, -18.724006, -64.130233, -17.49108]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_degradacioncv_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_degradacioncv_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_degradacioncv_1`).
[^metadata]: Metadatos de geonode:degradacioncv_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_degradacioncv_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_degradacioncv_1/datapackage.json`).
