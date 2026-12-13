---
type: "Dataset"
title: "Riesgo de vientos en la Cuenca Coroico"
description: "El mapa muestra el Riesgo de vientos en la Cuenca Coroico. El mapa de Riesgo de vientos, muestra la distribución de las áreas con distintos niveles de riesgo, por vientos en la cuenca del Río Coroico. Los datos están organizados en cinco categorías de riesgo: muy bajo, bajo, medio, alto y muy alto,…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc/metadata.json"
    title: "Metadatos de infospie:layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo de vientos en la Cuenca Coroico"
    alt_label:
      - "infospie:layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 428825
      sha256: "55894a164989f4f428d24a36eb84febaf61fd34c1158d84bfb3ddfd7b44e5195"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2089930
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 308065
      sha256: "3e553584300484e71f260609f6ccb6e0d42b8b2f9dba524d6ae141664f9f7416"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.53821, -16.413134, -67.227433, -15.102938]
---

# Riesgo de vientos en la Cuenca Coroico

El mapa muestra el Riesgo de vientos en la Cuenca Coroico. El mapa de Riesgo de vientos, muestra la distribución de las áreas con distintos niveles de riesgo, por vientos en la cuenca del Río Coroico. Los datos están organizados en cinco categorías de riesgo: muy bajo, bajo, medio, alto y muy alto, representadas por diferentes colores. 
En la categoría muy alto se encuentran los municipios de Teoponte (26%), Tipuani (18%) y Caranavi (17%) son los municipios con mayor proporción de áreas en esta categoría. 
En riesgo alto se encuentran los municipios de Tipuani que lidera con el 42%, seguido de Caranavi (32%) y Coroico (28%). 
En riesgo medio, se encuentran los municipios de Teoponte (28%) Guanay (17%) y Tipuani (26%) presentan una proporción significativa en esta categoría, mientras que  los municipios que se encuentran en riesgo muy bajo son: los municipios de Coripata (30%) y Guanay (19%) que concentran las áreas menos afectadas.

## Ficha técnica

- **Capa original:** `infospie:layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2792
- **Extensión WGS84:** `[-68.53821, -16.413134, -67.227433, -15.102938]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc`).
[^metadata]: Metadatos de infospie:layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_vientos_en_la_cuenca_coroico_yawkc/datapackage.json`).
