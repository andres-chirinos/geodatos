---
type: "Dataset"
title: "Plan Director Cuenca Rió Azero – Bosques"
description: "PDCRA (Plan Director de la Cuenca Rió Azero). Muestra las unidades de vegetación boscosa de la cuenca del Rió Azero."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_bosque"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_bosque)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_bosque/metadata.json"
    title: "Metadatos de geonode:azero_bosque en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_bosque/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rió Azero – Bosques"
    alt_label:
      - "geonode:azero_bosque"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_bosque"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_bosque/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8293350
      sha256: "a725bd4cbb86741a1a5d6d511f935559f30717bba4661b6b3f99b8530c9cec98"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_bosque/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 21128275
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_bosque/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2411235
      sha256: "81dcdf086038cf665890e6a698bcdd9176fd15d49e99cfcc9a8d8efcc80b2d2b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_bosque/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_bosque/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_bosque/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.684238, -20.098103, -63.900291, -18.977468]
---

# Plan Director Cuenca Rió Azero – Bosques

PDCRA (Plan Director de la Cuenca Rió Azero). Muestra las unidades de vegetación boscosa de la cuenca del Rió Azero.

## Ficha técnica

- **Capa original:** `geonode:azero_bosque`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_bosque`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_bosque)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.684238, -20.098103, -63.900291, -18.977468]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_bosque/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_bosque) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_bosque`).
[^metadata]: Metadatos de geonode:azero_bosque en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_bosque/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_bosque/datapackage.json`).
