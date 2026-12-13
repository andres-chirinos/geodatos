---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Caudal"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la información relevante del caudal de la red hídrica en la cuenca en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_caudal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_caudal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caudal/metadata.json"
    title: "Metadatos de geonode:caudal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caudal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Caudal"
    alt_label:
      - "geonode:caudal"
      - "geodatosbolivia_mmaya_siarh_2_geonode_caudal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_caudal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 163073
      sha256: "f3d697e529e249f2fda592164c444200a5de53d89fed533f69e12db6ad1d3f7a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_caudal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 478935
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_caudal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 124835
      sha256: "9d95ae01a0110e437a84c16586fcf3ecf24564731a93851b462c64187a8e7aa0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caudal/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caudal/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caudal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.364583, -21.367083, -65.427917, -20.320417]
---

# Plan Director Cuenca Río Cotagaita – Caudal

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la información relevante del caudal de la red  hídrica en la cuenca en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:caudal`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_caudal`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_caudal)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 80
- **Extensión WGS84:** `[-66.364583, -21.367083, -65.427917, -20.320417]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caudal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_caudal) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_caudal`).
[^metadata]: Metadatos de geonode:caudal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caudal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caudal/datapackage.json`).
