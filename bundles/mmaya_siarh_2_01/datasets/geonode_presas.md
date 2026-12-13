---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Presas"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de las presas, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_presas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_presas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_presas/metadata.json"
    title: "Metadatos de geonode:presas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_presas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Presas"
    alt_label:
      - "geonode:presas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_presas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_presas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4871
      sha256: "0ac58af6366a9e9d31ca7a0d998d14fb31fdbf3b75284ea2605a7df01ff08443"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_presas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7223
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_presas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20383
      sha256: "58df8941c6499ece421446fe484c9f8fc9f13a0d3168530b7e9f1750826ceb6e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_presas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_presas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_presas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.6514, -18.2486, -64.5731, -17.5814]
---

# Plan Director Cuenca Río Mizque - Presas

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de las presas, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:presas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_presas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_presas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-65.6514, -18.2486, -64.5731, -17.5814]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_presas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_presas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_presas`).
[^metadata]: Metadatos de geonode:presas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_presas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_presas/datapackage.json`).
