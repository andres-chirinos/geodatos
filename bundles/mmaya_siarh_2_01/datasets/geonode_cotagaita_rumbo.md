---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita – Rumbo (Geología Estructural)"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra información relevante de rumbo geológico en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_rumbo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_rumbo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_rumbo/metadata.json"
    title: "Metadatos de geonode:cotagaita_rumbo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_rumbo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita – Rumbo (Geología Estructural)"
    alt_label:
      - "geonode:cotagaita_rumbo"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_rumbo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_rumbo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7211
      sha256: "bf017bb7a728c0b7413c3f332aa7953ecc7b3efa2f70240ffc6407cbc8bdc1bc"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_rumbo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16331
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_rumbo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26902
      sha256: "7c1bb8c02cf6931187bc82cbcadf4771eccf0a44a825374b0a5ffe740430cfb4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_rumbo/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_rumbo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_rumbo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.314551, -21.253815, -65.437191, -20.58122]
---

# Plan Director Cuenca Río Cotagaita – Rumbo (Geología Estructural)

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra información relevante de rumbo geológico en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:cotagaita_rumbo`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_rumbo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_rumbo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 65
- **Extensión WGS84:** `[-66.314551, -21.253815, -65.437191, -20.58122]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_rumbo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_rumbo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_rumbo`).
[^metadata]: Metadatos de geonode:cotagaita_rumbo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_rumbo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_rumbo/datapackage.json`).
