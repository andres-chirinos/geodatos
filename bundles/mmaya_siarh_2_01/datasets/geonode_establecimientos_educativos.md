---
type: "Dataset"
title: "Plan Director Cuenca Río Grande - Establecimientos Educativos"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información de Establecimientos Educativos en la Cuenca del Plan Director del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_educativos/metadata.json"
    title: "Metadatos de geonode:establecimientos_educativos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_educativos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Grande - Establecimientos Educativos"
    alt_label:
      - "geonode:establecimientos_educativos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 342802
      sha256: "bbdb0d1cf70b95bc174b2c75e235eb0ebadbb40de84d908a832b956796c697d8"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2367242
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 122207
      sha256: "24afc72eaaece611895b40a0a764ed823c4099f53a9843430eb9e70e4d8ca2cd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_educativos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_educativos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_educativos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.846579, -20.048446, -62.55304, -16.311594]
---

# Plan Director Cuenca Río Grande - Establecimientos Educativos

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información de Establecimientos Educativos en la Cuenca del Plan Director del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:establecimientos_educativos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4885
- **Extensión WGS84:** `[-66.846579, -20.048446, -62.55304, -16.311594]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_educativos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_establecimientos_educativos`).
[^metadata]: Metadatos de geonode:establecimientos_educativos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_educativos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_establecimientos_educativos/datapackage.json`).
