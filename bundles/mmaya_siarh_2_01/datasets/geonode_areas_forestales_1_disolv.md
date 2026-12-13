---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Áreas Forestales"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las áreas forestales que existe en la cuenca del rio pampa Huari, clasificados según tipo: área forestal y Áreas verdes urbano."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_1_disolv"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_1_disolv)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_forestales_1_disolv/metadata.json"
    title: "Metadatos de geonode:areas_forestales_1_disolv en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_forestales_1_disolv/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Áreas Forestales"
    alt_label:
      - "geonode:areas_forestales_1_disolv"
      - "geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_1_disolv"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_1_disolv/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32615
      sha256: "d4b836a73109036f8c2573550c26a261f7f93b25c76f796a5d6e9bd1357ea466"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_1_disolv/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 106104
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_1_disolv/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36899
      sha256: "aef40bab8b22bbbe677f2333169d8a25611ff8a2e50628828bca51d05643af54"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_forestales_1_disolv/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_forestales_1_disolv/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_forestales_1_disolv/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.884817, -19.609129, -65.727059, -19.451251]
---

# Plan Director Cuenca Río Pampa Huari – Áreas Forestales

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las áreas forestales que existe en la cuenca del rio pampa Huari, clasificados según tipo: área forestal y Áreas verdes urbano.

## Ficha técnica

- **Capa original:** `geonode:areas_forestales_1_disolv`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_1_disolv`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_1_disolv)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-65.884817, -19.609129, -65.727059, -19.451251]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_forestales_1_disolv/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_1_disolv) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_areas_forestales_1_disolv`).
[^metadata]: Metadatos de geonode:areas_forestales_1_disolv en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_forestales_1_disolv/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areas_forestales_1_disolv/datapackage.json`).
