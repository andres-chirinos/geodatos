---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Lagunas"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de las lagunas, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lagunas_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_lagunas_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagunas_1/metadata.json"
    title: "Metadatos de geonode:lagunas_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagunas_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Lagunas"
    alt_label:
      - "geonode:lagunas_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_lagunas_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lagunas_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12759
      sha256: "b2fe2b4ea1bc58281a5ac0025bd486f798a77010f173faa7844d159b20e4468c"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lagunas_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 33450
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_lagunas_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20204
      sha256: "079e7985a3fec32d3b1adfd18efc3de114de38bdfbbe3c532814f9807aa096cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagunas_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagunas_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagunas_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.670139, -18.308194, -64.62125, -17.53625]
---

# Plan Director Cuenca Río Mizque - Lagunas

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de las lagunas, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:lagunas_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_lagunas_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lagunas_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-65.670139, -18.308194, -64.62125, -17.53625]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagunas_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_lagunas_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_lagunas_1`).
[^metadata]: Metadatos de geonode:lagunas_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagunas_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_lagunas_1/datapackage.json`).
