---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Estaciones Meteorológicas"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de las estaciones meteorologicas, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estacionesmeteorologicas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estacionesmeteorologicas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estacionesmeteorologicas/metadata.json"
    title: "Metadatos de geonode:estacionesmeteorologicas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estacionesmeteorologicas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Estaciones Meteorológicas"
    alt_label:
      - "geonode:estacionesmeteorologicas"
      - "geodatosbolivia_mmaya_siarh_2_geonode_estacionesmeteorologicas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estacionesmeteorologicas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3482
      sha256: "dfc1c7b51d2fb43864fb63e6555dabff10f6a71376536d773b7d8d3df8277d05"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estacionesmeteorologicas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2833
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estacionesmeteorologicas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22284
      sha256: "0a37c0943825520c80c2155ba3642855b0c9287832892189f9face6d277eedd5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estacionesmeteorologicas/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estacionesmeteorologicas/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estacionesmeteorologicas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.390278, -18.206944, -64.346611, -17.769167]
---

# Plan Director Cuenca Río Mizque - Estaciones Meteorológicas

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de las estaciones meteorologicas, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:estacionesmeteorologicas`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_estacionesmeteorologicas`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estacionesmeteorologicas)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-65.390278, -18.206944, -64.346611, -17.769167]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estacionesmeteorologicas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estacionesmeteorologicas) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estacionesmeteorologicas`).
[^metadata]: Metadatos de geonode:estacionesmeteorologicas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estacionesmeteorologicas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estacionesmeteorologicas/datapackage.json`).
