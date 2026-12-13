---
type: "Dataset"
title: "Plan Director Cuenca Río Grande - Áreas Protegidas Nacionales"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra información relevante de Áreas Protegidas a nivel Nacional en la Cuenca del Plan Director del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aps_nacionales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aps_nacionales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_nacionales/metadata.json"
    title: "Metadatos de geonode:aps_nacionales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_nacionales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Grande - Áreas Protegidas Nacionales"
    alt_label:
      - "geonode:aps_nacionales"
      - "geodatosbolivia_mmaya_siarh_2_geonode_aps_nacionales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aps_nacionales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 58217
      sha256: "5901ff8e8ef99bbbd5a7a97600c3e169b8677dfb1b3ddf39549fc9dd75948043"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aps_nacionales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 157420
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_aps_nacionales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 56784
      sha256: "2cccaa6d5674593edfba8c1810c887720e3af1040ab6d3c66d23707b2fe541f3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_nacionales/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_nacionales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_nacionales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.73559, -19.761361, -63.481868, -16.90384]
---

# Plan Director Cuenca Río Grande - Áreas Protegidas Nacionales

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra información relevante de Áreas Protegidas a nivel Nacional en la Cuenca del Plan Director del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:aps_nacionales`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_aps_nacionales`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aps_nacionales)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-66.73559, -19.761361, -63.481868, -16.90384]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_nacionales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_aps_nacionales) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_aps_nacionales`).
[^metadata]: Metadatos de geonode:aps_nacionales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_nacionales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_aps_nacionales/datapackage.json`).
