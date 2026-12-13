---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní - Áreas Protegidas Municipales"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de las áreas protegidas Municipales, en el marco del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_areas_municipales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_areas_municipales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_municipales/metadata.json"
    title: "Metadatos de geonode:areas_municipales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_municipales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní - Áreas Protegidas Municipales"
    alt_label:
      - "geonode:areas_municipales"
      - "geodatosbolivia_mmaya_siarh_2_geonode_areas_municipales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_areas_municipales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 122693
      sha256: "7457c4ce31041274c25b3f3deb06ca33c9bc4de1b2fda8c0aeb7c997ee1beff9"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_areas_municipales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 311087
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_areas_municipales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34121
      sha256: "abed8c3a4ba69d4d526b14a64ceca7ba77ec0040c912948d3624cae2c1b76bd2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_municipales/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_municipales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_municipales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.507727, -18.350358, -63.907995, -16.005251]
---

# Plan Director Cuenca Río Yapacaní - Áreas Protegidas Municipales

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la ubicación y la información relevante de las áreas protegidas Municipales, en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:areas_municipales`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_areas_municipales`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_areas_municipales)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-64.507727, -18.350358, -63.907995, -16.005251]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_municipales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_areas_municipales) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_areas_municipales`).
[^metadata]: Metadatos de geonode:areas_municipales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_municipales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_municipales/datapackage.json`).
