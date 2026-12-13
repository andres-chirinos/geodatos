---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - Red de Alcantarillado"
description: "PDCRPH (Plan Director de la Cuenca Río Pampa Huari). Muestra la georreferenciación e información relevante de las red de alcantarillado en el área del Plan Director de la Cuenca del Río Pampa Huari."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_red_alcantarillado"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_red_alcantarillado)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_alcantarillado/metadata.json"
    title: "Metadatos de geonode:red_alcantarillado en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_alcantarillado/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari - Red de Alcantarillado"
    alt_label:
      - "geonode:red_alcantarillado"
      - "geodatosbolivia_mmaya_siarh_2_geonode_red_alcantarillado"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_red_alcantarillado/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 96053
      sha256: "ca5b7bb864035193cd8cf5ce67397d78a1ff434d2e6e6acbe4501e009e05832b"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_red_alcantarillado/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 362119
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_red_alcantarillado/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 90427
      sha256: "f53d17f63338e9485973eab901dff74476361aed6a8722bd883c136c9c76de9b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_alcantarillado/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_alcantarillado/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_alcantarillado/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.787458, -19.609065, -65.728009, -19.552563]
---

# Plan Director Cuenca Río Pampa Huari - Red de Alcantarillado

PDCRPH (Plan Director de la Cuenca Río Pampa Huari). Muestra la georreferenciación e información relevante de las red de alcantarillado en el área del Plan Director de la Cuenca del Río Pampa Huari.

## Ficha técnica

- **Capa original:** `geonode:red_alcantarillado`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_red_alcantarillado`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_red_alcantarillado)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 828
- **Extensión WGS84:** `[-65.787458, -19.609065, -65.728009, -19.552563]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_alcantarillado/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_red_alcantarillado) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_red_alcantarillado`).
[^metadata]: Metadatos de geonode:red_alcantarillado en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_alcantarillado/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_red_alcantarillado/datapackage.json`).
