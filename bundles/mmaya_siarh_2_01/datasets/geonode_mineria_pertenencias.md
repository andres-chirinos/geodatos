---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Minería Pertenencias"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la ubicación y la información relevante de minería pertenencias, en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_pertenencias/metadata.json"
    title: "Metadatos de geonode:mineria_pertenencias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_pertenencias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Minería Pertenencias"
    alt_label:
      - "geonode:mineria_pertenencias"
      - "geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 78975
      sha256: "bb98ccef4de8b51f0d6e6a07876e82c044d2302e9a031162a1c36c09497f7a64"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 284951
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 98780
      sha256: "e7fa4a19e7614bc5c3a65c0cd8d691566f8a9713641fd12644dc24276128a033"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_pertenencias/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_pertenencias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_pertenencias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.379641, -21.347664, -65.576092, -20.418633]
---

# Plan Director Cuenca Río Cotagaita – Minería Pertenencias

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la ubicación y la información relevante de minería pertenencias, en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:mineria_pertenencias`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 300
- **Extensión WGS84:** `[-66.379641, -21.347664, -65.576092, -20.418633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_pertenencias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mineria_pertenencias`).
[^metadata]: Metadatos de geonode:mineria_pertenencias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_pertenencias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mineria_pertenencias/datapackage.json`).
