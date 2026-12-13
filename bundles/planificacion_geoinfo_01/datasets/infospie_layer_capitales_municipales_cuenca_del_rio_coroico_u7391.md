---
type: "Dataset"
title: "Capitales Municipales (Cuenca del Río Coroico)"
description: "El mapa muestra las capitales de los municipios involucrados en el análisis de riesgos, amenazas y vulnerabilidad al cambio climático en la cuenca del río Coroico para la propuesta de zonificación agroecológica de la cuenca."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_cuenca_del_r_b1bf257d194f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_cuenca_del_r_b1bf257d194f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capitales_municipales_cuenca_del_rio_coroico_u7391/metadata.json"
    title: "Metadatos de infospie:layer_capitales_municipales_cuenca_del_rio_coroico_u7391 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capitales_municipales_cuenca_del_rio_coroico_u7391/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Capitales Municipales (Cuenca del Río Coroico)"
    alt_label:
      - "infospie:layer_capitales_municipales_cuenca_del_rio_coroico_u7391"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_cuenca_del_r_b1bf257d194f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_cuenca_del_r_b1bf257d194f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3123
      sha256: "5eed4210633caf871d3ee2389e86ea9981088eb27ddbcb967767b5b78e987613"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_cuenca_del_r_b1bf257d194f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2408
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_cuenca_del_r_b1bf257d194f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18279
      sha256: "b511e14b9b9d93825c445868fa45c300c55bdaec95a384fd95e6a35f036985f6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capitales_municipales_cuenca_del_rio_coroico_u7391/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capitales_municipales_cuenca_del_rio_coroico_u7391/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capitales_municipales_cuenca_del_rio_coroico_u7391/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.020798, -16.314489, -67.194624, -15.495701]
---

# Capitales Municipales (Cuenca del Río Coroico)

El mapa muestra las capitales de los municipios involucrados en el análisis de riesgos, amenazas y vulnerabilidad al cambio climático en la cuenca del río Coroico para la propuesta de zonificación agroecológica de la cuenca.

## Ficha técnica

- **Capa original:** `infospie:layer_capitales_municipales_cuenca_del_rio_coroico_u7391`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_cuenca_del_r_b1bf257d194f`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_cuenca_del_r_b1bf257d194f)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-68.020798, -16.314489, -67.194624, -15.495701]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capitales_municipales_cuenca_del_rio_coroico_u7391/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_cuenca_del_r_b1bf257d194f) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_capitales_municipales_cuenca_del_r_b1bf257d194f`).
[^metadata]: Metadatos de infospie:layer_capitales_municipales_cuenca_del_rio_coroico_u7391 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capitales_municipales_cuenca_del_rio_coroico_u7391/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capitales_municipales_cuenca_del_rio_coroico_u7391/datapackage.json`).
