---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza – Localidades"
description: "PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la ubicación y la información relevante de las localidades en el marco del Plan Director de la Cuenca del Río Tupiza."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_localidades_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_localidades_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades_1/metadata.json"
    title: "Metadatos de geonode:localidades_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza – Localidades"
    alt_label:
      - "geonode:localidades_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_localidades_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_localidades_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18875
      sha256: "7bd553c2a0b1ca1f7fa2abcccaa67f9e9102c64b902d10c0a77c98725a4bc9dd"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_localidades_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 119683
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_localidades_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 34990
      sha256: "871a1751d31214dd2590b55ceab91c9e0db5b4bf5fa151beee870605c9a9d9d9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.315666, -21.507241, -65.703511, -21.073284]
---

# Plan Director Cuenca Río Tupiza – Localidades

PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la ubicación y la información relevante de las localidades en el marco del Plan Director de la Cuenca del Río Tupiza.

## Ficha técnica

- **Capa original:** `geonode:localidades_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_localidades_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_localidades_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 167
- **Extensión WGS84:** `[-66.315666, -21.507241, -65.703511, -21.073284]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_localidades_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_localidades_1`).
[^metadata]: Metadatos de geonode:localidades_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades_1/datapackage.json`).
