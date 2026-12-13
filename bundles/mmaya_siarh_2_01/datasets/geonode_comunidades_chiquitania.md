---
type: "Dataset"
title: "Comunidades"
description: "Comunidades Municipios de la Chiquitania"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_comunidades_chiquitania"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_comunidades_chiquitania)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidades_chiquitania/metadata.json"
    title: "Metadatos de geonode:comunidades_chiquitania en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidades_chiquitania/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Comunidades"
    alt_label:
      - "geonode:comunidades_chiquitania"
      - "geodatosbolivia_mmaya_siarh_2_geonode_comunidades_chiquitania"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_comunidades_chiquitania/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 83772
      sha256: "9be273666707a1969d06982ecebdff98f887e0e4068dedcbe5ee77e93e2f093f"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_comunidades_chiquitania/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 514134
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_comunidades_chiquitania/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 65953
      sha256: "dec9feccaa63d64f7ef9fd40875f6c530ec0e02d37fdc3a368b9454ee20a564b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidades_chiquitania/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidades_chiquitania/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidades_chiquitania/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.229826, -20.350515, -57.767168, -13.545484]
---

# Comunidades

Comunidades Municipios de la Chiquitania

## Ficha técnica

- **Capa original:** `geonode:comunidades_chiquitania`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_comunidades_chiquitania`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_comunidades_chiquitania)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 967
- **Extensión WGS84:** `[-64.229826, -20.350515, -57.767168, -13.545484]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidades_chiquitania/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_comunidades_chiquitania) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_comunidades_chiquitania`).
[^metadata]: Metadatos de geonode:comunidades_chiquitania en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidades_chiquitania/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidades_chiquitania/datapackage.json`).
