---
type: "Dataset"
title: "Plan Director Cuenca Rio Azero - Estaciones Hidrológicas"
description: "PDCRA (Plan Director de la Cuenca Rio Azero). Muestra las estaciones Hidrológicas consideradas en el estudio hidrológico, balance hídrico y Gestión de Agua realizado en el marco del Estudio: Diagnóstico Integral y formulación de la propuesta de lineamientos estratégicos e institucionales para el Pl…"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_est_hidrologicas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_est_hidrologicas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_est_hidrologicas/metadata.json"
    title: "Metadatos de geonode:azero_est_hidrologicas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_est_hidrologicas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Azero - Estaciones Hidrológicas"
    alt_label:
      - "geonode:azero_est_hidrologicas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_est_hidrologicas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_est_hidrologicas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1475
      sha256: "e248d11fd78a7aa4bdc24af48a22f068b841dacee5ae44d381e4eb30151b7522"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_est_hidrologicas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 337
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_est_hidrologicas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16685
      sha256: "57b93618c5fb5d1c84f11906ccf818caedd44d2888caa2ac0dfbee9e4ccf9080"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_est_hidrologicas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_est_hidrologicas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_est_hidrologicas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.0756, -19.6112, -64.0756, -19.6112]
---

# Plan Director Cuenca Rio Azero - Estaciones Hidrológicas

PDCRA (Plan Director de la Cuenca Rio Azero). Muestra las estaciones Hidrológicas consideradas en el estudio hidrológico, balance hídrico y Gestión de Agua realizado en el marco del Estudio: Diagnóstico Integral y formulación de la propuesta de lineamientos estratégicos e institucionales para el Plan Director de la Cuenca Azero.

## Ficha técnica

- **Capa original:** `geonode:azero_est_hidrologicas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_est_hidrologicas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_est_hidrologicas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-64.0756, -19.6112, -64.0756, -19.6112]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_est_hidrologicas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_est_hidrologicas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_est_hidrologicas`).
[^metadata]: Metadatos de geonode:azero_est_hidrologicas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_est_hidrologicas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_est_hidrologicas/datapackage.json`).
