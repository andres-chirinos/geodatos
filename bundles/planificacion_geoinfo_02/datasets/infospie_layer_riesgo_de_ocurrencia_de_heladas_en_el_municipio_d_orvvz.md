---
type: "Dataset"
title: "Riesgo de Ocurrencia de Heladas en el Municipio de Camiri - PTDI"
description: "El mapa muestra el nivel de ocurrencia de heladas, clasificado según el grado de riesgo que presenta el municipio de Camiri, según el PTDI 2021 - 2025."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_ocurrencia_de_heladas_en_cbffb8bf9019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_ocurrencia_de_heladas_en_cbffb8bf9019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_ocurrencia_de_heladas_en_el_municipio_d_orvvz/metadata.json"
    title: "Metadatos de infospie:layer_riesgo_de_ocurrencia_de_heladas_en_el_municipio_d_orvvz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_ocurrencia_de_heladas_en_el_municipio_d_orvvz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo de Ocurrencia de Heladas en el Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_riesgo_de_ocurrencia_de_heladas_en_el_municipio_d_orvvz"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_ocurrencia_de_heladas_en_cbffb8bf9019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_ocurrencia_de_heladas_en_cbffb8bf9019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 51818
      sha256: "587c1b1b1d65e93cc06e4fb855156480834ea94dbcd21d20c0c614d73a5da0c2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_ocurrencia_de_heladas_en_cbffb8bf9019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 212604
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_ocurrencia_de_heladas_en_cbffb8bf9019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 75079
      sha256: "61a90037fe2a5875f5517c53d0e87352df9356ca9247275ffc1066faf86a04d2"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_ocurrencia_de_heladas_en_el_municipio_d_orvvz/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_ocurrencia_de_heladas_en_el_municipio_d_orvvz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_ocurrencia_de_heladas_en_el_municipio_d_orvvz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.698162, -20.241786, -63.2929, -19.860009]
---

# Riesgo de Ocurrencia de Heladas en el Municipio de Camiri - PTDI

El mapa muestra el nivel de ocurrencia de heladas, clasificado según el grado de riesgo que presenta el municipio de Camiri, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_riesgo_de_ocurrencia_de_heladas_en_el_municipio_d_orvvz`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_ocurrencia_de_heladas_en_cbffb8bf9019`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_ocurrencia_de_heladas_en_cbffb8bf9019)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 193
- **Extensión WGS84:** `[-63.698162, -20.241786, -63.2929, -19.860009]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_ocurrencia_de_heladas_en_el_municipio_d_orvvz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_ocurrencia_de_heladas_en_cbffb8bf9019) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_ocurrencia_de_heladas_en_cbffb8bf9019`).
[^metadata]: Metadatos de infospie:layer_riesgo_de_ocurrencia_de_heladas_en_el_municipio_d_orvvz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_ocurrencia_de_heladas_en_el_municipio_d_orvvz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_ocurrencia_de_heladas_en_el_municipio_d_orvvz/datapackage.json`).
