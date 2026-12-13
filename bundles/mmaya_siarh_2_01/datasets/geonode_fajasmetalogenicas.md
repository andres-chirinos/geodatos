---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Fajas Metalogenicas"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de fajas metalogenicas, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fajasmetalogenicas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_fajasmetalogenicas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fajasmetalogenicas/metadata.json"
    title: "Metadatos de geonode:fajasmetalogenicas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fajasmetalogenicas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Fajas Metalogenicas"
    alt_label:
      - "geonode:fajasmetalogenicas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_fajasmetalogenicas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fajasmetalogenicas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 268253
      sha256: "f466db616bfc90b6654f484189901b53a240af142e15ab84e6f8eb06ffc95303"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fajasmetalogenicas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 538932
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_fajasmetalogenicas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 58293
      sha256: "514d5108c617fb17119debe7f57b461d10369c8ef164f528104154d61eadec8e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fajasmetalogenicas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fajasmetalogenicas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fajasmetalogenicas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.139102, -18.02756, -67.697298, -15.981302]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Fajas Metalogenicas

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de fajas metalogenicas, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:fajasmetalogenicas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_fajasmetalogenicas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fajasmetalogenicas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-69.139102, -18.02756, -67.697298, -15.981302]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fajasmetalogenicas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_fajasmetalogenicas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_fajasmetalogenicas`).
[^metadata]: Metadatos de geonode:fajasmetalogenicas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fajasmetalogenicas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_fajasmetalogenicas/datapackage.json`).
