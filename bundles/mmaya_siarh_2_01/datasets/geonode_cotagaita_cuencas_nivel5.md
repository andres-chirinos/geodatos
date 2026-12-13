---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita - Microcuencas"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la microcuencs y la información relevante, en el marco del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_cuencas_nivel5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_cuencas_nivel5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_cuencas_nivel5/metadata.json"
    title: "Metadatos de geonode:cotagaita_cuencas_nivel5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_cuencas_nivel5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita - Microcuencas"
    alt_label:
      - "geonode:cotagaita_cuencas_nivel5"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_cuencas_nivel5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_cuencas_nivel5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 449002
      sha256: "3d7e9c1ac89f07a92db327c0badfd0addc2860cd8b7c8f875de488fc0dfa87d3"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_cuencas_nivel5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1125203
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_cuencas_nivel5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 121203
      sha256: "417d1adf96ce9a4379ac250cff4c9ca3ebd8857a07bdc40140fecc64879dd7f0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_cuencas_nivel5/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_cuencas_nivel5/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_cuencas_nivel5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.370477, -21.375014, -65.415501, -20.294419]
---

# Plan Director Cuenca Río Cotagaita - Microcuencas

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la microcuencs y  la información relevante, en el marco del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:cotagaita_cuencas_nivel5`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_cuencas_nivel5`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_cuencas_nivel5)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-66.370477, -21.375014, -65.415501, -20.294419]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_cuencas_nivel5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_cuencas_nivel5) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cotagaita_cuencas_nivel5`).
[^metadata]: Metadatos de geonode:cotagaita_cuencas_nivel5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_cuencas_nivel5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cotagaita_cuencas_nivel5/datapackage.json`).
