---
type: "Dataset"
title: "Centros Educativos"
description: "Ubicación de centros educativos al 2016"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos_2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos_2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_educativos_2016/metadata.json"
    title: "Metadatos de geonode:centros_educativos_2016_ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_educativos_2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros Educativos"
    alt_label:
      - "geonode:centros_educativos_2016_"
      - "geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos_2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos_2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 945388
      sha256: "d9b1a86e409376232397f2ca490eca28de523e8a7398273b7278f3215c72e1c8"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos_2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5798417
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos_2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 265497
      sha256: "5b0b54dc39e7e2cd690ae782911e1a0b6c679dd516948abcf466b3cad51ad9b8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_educativos_2016/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_educativos_2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_educativos_2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.564775, -22.851759, -57.705266, -10.058105]
---

# Centros Educativos

Ubicación de centros educativos al 2016

## Ficha técnica

- **Capa original:** `geonode:centros_educativos_2016_`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos_2016`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos_2016)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15749
- **Extensión WGS84:** `[-69.564775, -22.851759, -57.705266, -10.058105]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_educativos_2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos_2016) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_centros_educativos_2016`).
[^metadata]: Metadatos de geonode:centros_educativos_2016_ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_educativos_2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_centros_educativos_2016/datapackage.json`).
