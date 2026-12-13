---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza – Gradiente Altitudinal"
description: "PDCRT (Plan Director Cuenca Río Tupiza). Muestra la información relevante del gradiente altitudinal que comprende: * < 3,500 m * 3,500 -4000 m * 4,000 -4500 m * >4,500 m"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_gradiente_altitudinal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_gradiente_altitudinal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_gradiente_altitudinal/metadata.json"
    title: "Metadatos de geonode:gradiente_altitudinal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_gradiente_altitudinal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza – Gradiente Altitudinal"
    alt_label:
      - "geonode:gradiente_altitudinal"
      - "geodatosbolivia_mmaya_siarh_2_geonode_gradiente_altitudinal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_gradiente_altitudinal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 401083
      sha256: "d36e309adaa663434f609ad6921c867d771707247ee13dfdb789f090f6053352"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_gradiente_altitudinal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1310108
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_gradiente_altitudinal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 221551
      sha256: "85499ae514a1e1b831ec7908963e2b133e7a416e4d709127459e94d10e7a0e25"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_gradiente_altitudinal/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_gradiente_altitudinal/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_gradiente_altitudinal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.320517, -21.518376, -65.656307, -21.061702]
---

# Plan Director Cuenca Río Tupiza – Gradiente Altitudinal

PDCRT (Plan Director Cuenca Río Tupiza). Muestra  la información relevante del gradiente altitudinal que comprende:
* < 3,500 m
* 3,500 -4000 m
* 4,000 -4500 m
* >4,500 m

## Ficha técnica

- **Capa original:** `geonode:gradiente_altitudinal`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_gradiente_altitudinal`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_gradiente_altitudinal)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-66.320517, -21.518376, -65.656307, -21.061702]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_gradiente_altitudinal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_gradiente_altitudinal) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_gradiente_altitudinal`).
[^metadata]: Metadatos de geonode:gradiente_altitudinal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_gradiente_altitudinal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_gradiente_altitudinal/datapackage.json`).
