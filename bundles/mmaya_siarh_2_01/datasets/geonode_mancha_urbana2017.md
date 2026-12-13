---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní – Mancha Urbana 2017"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la información relevante deL crecimiento de la mancha urbana al año 2017, en el marco del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mancha_urbana2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mancha_urbana2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancha_urbana2017/metadata.json"
    title: "Metadatos de geonode:mancha_urbana2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancha_urbana2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní – Mancha Urbana 2017"
    alt_label:
      - "geonode:mancha_urbana2017"
      - "geodatosbolivia_mmaya_siarh_2_geonode_mancha_urbana2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mancha_urbana2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 46991
      sha256: "a78fb4af6603bfa5363cb5790b23e125067795aeffbffa16d56564754b906c88"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mancha_urbana2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 121113
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mancha_urbana2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42016
      sha256: "2a07d8838c71df0b3ac6881d3676dd7c106ec01f6bd982040599916fcc5925b2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancha_urbana2017/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancha_urbana2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancha_urbana2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.305396, -18.5289, -63.516843, -16.646132]
---

# Plan Director Cuenca Río Yapacaní – Mancha Urbana 2017

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la información relevante deL crecimiento de la mancha urbana al  año 2017, en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:mancha_urbana2017`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_mancha_urbana2017`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mancha_urbana2017)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 89
- **Extensión WGS84:** `[-64.305396, -18.5289, -63.516843, -16.646132]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancha_urbana2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mancha_urbana2017) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mancha_urbana2017`).
[^metadata]: Metadatos de geonode:mancha_urbana2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancha_urbana2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancha_urbana2017/datapackage.json`).
