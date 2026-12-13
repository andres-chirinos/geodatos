---
type: "Dataset"
title: "Plan Director Cuenca Río Grande - Estaciones Meteorológicas"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información de las Estaciones Meteorológicas en la Cuenca del Plan Director del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_meteorologicas/metadata.json"
    title: "Metadatos de geonode:estaciones_meteorologicas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_meteorologicas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Grande - Estaciones Meteorológicas"
    alt_label:
      - "geonode:estaciones_meteorologicas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7544
      sha256: "56a23dea5c052fc9d599d106bac0e52ef38fd617411aaf5c2e8ba879d5d6d77c"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21054
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26579
      sha256: "b0b564513a7508aeafa6af37470c3f51bb2d4189a1c16c52d541424c0bae2d52"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_meteorologicas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_meteorologicas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_meteorologicas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.582306, -19.983889, -62.883333, -16.816667]
---

# Plan Director Cuenca Río Grande - Estaciones Meteorológicas

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información de las Estaciones Meteorológicas en la Cuenca del Plan Director del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:estaciones_meteorologicas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 56
- **Extensión WGS84:** `[-66.582306, -19.983889, -62.883333, -16.816667]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_meteorologicas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estaciones_meteorologicas`).
[^metadata]: Metadatos de geonode:estaciones_meteorologicas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_meteorologicas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estaciones_meteorologicas/datapackage.json`).
