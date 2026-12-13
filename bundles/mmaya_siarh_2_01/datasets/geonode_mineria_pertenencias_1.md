---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza – Minería Pertenencias"
description: "PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la ubicación y la información relevante Minería Pertenencias de en el marco del Plan Director de la Cuenca del Río Tupiza."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_pertenencias_1/metadata.json"
    title: "Metadatos de geonode:mineria_pertenencias_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_pertenencias_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza – Minería Pertenencias"
    alt_label:
      - "geonode:mineria_pertenencias_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 33211
      sha256: "36d3dc0a5101c02fc705c02ffe28fdb330ab18e3aec50b6bbadaa5f0b69b1ea5"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 93443
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40155
      sha256: "336b6c5de06994f58d74767d1c2cec2bcac595f7c5eb107cbb71a47078032e13"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_pertenencias_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_pertenencias_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_pertenencias_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.346498, -21.471853, -65.670911, -21.09463]
---

# Plan Director Cuenca Río Tupiza – Minería Pertenencias

PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la ubicación y la información relevante Minería Pertenencias de en el marco del Plan Director de la Cuenca del Río Tupiza.

## Ficha técnica

- **Capa original:** `geonode:mineria_pertenencias_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 76
- **Extensión WGS84:** `[-66.346498, -21.471853, -65.670911, -21.09463]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_pertenencias_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias_1`).
[^metadata]: Metadatos de geonode:mineria_pertenencias_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_pertenencias_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_pertenencias_1/datapackage.json`).
