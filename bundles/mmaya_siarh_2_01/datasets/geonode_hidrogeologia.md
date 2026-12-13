---
type: "Dataset"
title: "Plan Director Cuenca Rio Grande - Hidrogeología"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la zonificación de Unidades Hidrogeológicas en el marco del Plan Director de la Cuenca del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia/metadata.json"
    title: "Metadatos de geonode:hidrogeologia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Grande - Hidrogeología"
    alt_label:
      - "geonode:hidrogeologia"
      - "geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1259551
      sha256: "ba50533cbb6aef5fc27077c2d6b9f6325ca931b79814ad117092c95dda8fee64"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2572342
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 110081
      sha256: "5cf3d19b88319ffde3fb0b48f836457f53d3a87036af62d96a7f1c3ca5848f54"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.892401, -20.100009, -62.472788, -15.924169]
---

# Plan Director Cuenca Rio Grande - Hidrogeología

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la zonificación de Unidades Hidrogeológicas en el marco del Plan Director de la Cuenca del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:hidrogeologia`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-66.892401, -20.100009, -62.472788, -15.924169]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_hidrogeologia`).
[^metadata]: Metadatos de geonode:hidrogeologia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_hidrogeologia/datapackage.json`).
