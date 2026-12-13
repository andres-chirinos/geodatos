---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza – Cuerpos de Agua"
description: "PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la ubicación y la información relevante de los cuerpos de agua en el marco del Plan Director de la Cuenca del Río Tupiza."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuerpo_agua"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuerpo_agua)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpo_agua/metadata.json"
    title: "Metadatos de geonode:cuerpo_agua en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpo_agua/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza – Cuerpos de Agua"
    alt_label:
      - "geonode:cuerpo_agua"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cuerpo_agua"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuerpo_agua/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4162
      sha256: "a668b525f61df3b14e289a4bf0b67863d37eba57732e625bd4bbd6c89f90ea18"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuerpo_agua/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4908
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuerpo_agua/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18523
      sha256: "706a75328672037f39e4c5f8c3276afe6ef44964622b057ec1205513bcf7d11b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpo_agua/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpo_agua/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpo_agua/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.097068, -21.422743, -66.07508, -21.408047]
---

# Plan Director Cuenca Río Tupiza – Cuerpos de Agua

PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la ubicación y la información relevante de los cuerpos de agua en el marco del Plan Director de la Cuenca del Río Tupiza.

## Ficha técnica

- **Capa original:** `geonode:cuerpo_agua`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cuerpo_agua`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuerpo_agua)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-66.097068, -21.422743, -66.07508, -21.408047]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpo_agua/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuerpo_agua) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuerpo_agua`).
[^metadata]: Metadatos de geonode:cuerpo_agua en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpo_agua/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuerpo_agua/datapackage.json`).
