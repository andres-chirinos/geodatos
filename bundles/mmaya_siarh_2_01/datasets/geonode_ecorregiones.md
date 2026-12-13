---
type: "Dataset"
title: "Plan Director Cuenca Río Grande – Ecorregiones"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra información de cobertura de Ecorregiones en la Cuenca del Plan Director del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecorregiones/metadata.json"
    title: "Metadatos de geonode:ecorregiones en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecorregiones/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Grande – Ecorregiones"
    alt_label:
      - "geonode:ecorregiones"
      - "geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1538392
      sha256: "a64a616fd6da5bcb11d007b03d6182cecf27f165b550c86b715b628de554bcde"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3900223
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 221416
      sha256: "63031830ed2af85322007d12e2e63f2867fbd5e62e7b2965d31c53435a33fbf3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecorregiones/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecorregiones/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecorregiones/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.892401, -20.100009, -62.472788, -15.924169]
---

# Plan Director Cuenca Río Grande – Ecorregiones

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra información de cobertura de Ecorregiones en la Cuenca del Plan Director del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:ecorregiones`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-66.892401, -20.100009, -62.472788, -15.924169]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecorregiones/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ecorregiones`).
[^metadata]: Metadatos de geonode:ecorregiones en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecorregiones/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ecorregiones/datapackage.json`).
