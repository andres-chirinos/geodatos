---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Minería Cuadriculas"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la ubicación y la información relevante de minería cuadriculas, en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mineria_cuadriculas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mineria_cuadriculas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_cuadriculas/metadata.json"
    title: "Metadatos de geonode:mineria_cuadriculas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_cuadriculas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Minería Cuadriculas"
    alt_label:
      - "geonode:mineria_cuadriculas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_mineria_cuadriculas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mineria_cuadriculas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28684
      sha256: "355c33a1f0d16ae3e7b4b9bb9d0a841ba7688df4ed80d7310c99ab14c1a5c222"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mineria_cuadriculas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 97337
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mineria_cuadriculas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 57600
      sha256: "d209da8f1de90e1bba79afd63f8c733ff322036bb1e4a1b080bdc9fcbf8c3573"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_cuadriculas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_cuadriculas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_cuadriculas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.383203, -21.402863, -65.425148, -20.364271]
---

# Plan Director Cuenca Río Cotagaita – Minería Cuadriculas

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la ubicación y la información relevante de minería cuadriculas, en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:mineria_cuadriculas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_mineria_cuadriculas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mineria_cuadriculas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 158
- **Extensión WGS84:** `[-66.383203, -21.402863, -65.425148, -20.364271]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_cuadriculas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mineria_cuadriculas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mineria_cuadriculas`).
[^metadata]: Metadatos de geonode:mineria_cuadriculas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_cuadriculas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_cuadriculas/datapackage.json`).
