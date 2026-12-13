---
type: "Dataset"
title: "Riesgo de deforestación en la Cuenca Coroico"
description: "El mapa muestra el Riesgo de deforestación en la Cuenca Coroico. Este mapa muestra la distribución del riesgo de deforestación y un análisis en la cuenca del Río Coroico. Clasificado en diferentes niveles de riesgos. La concentración de riesgo alto o muy alto se encuentra ubicado al Noreste y en la…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_en_la_cuen_87cd098d9c7a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_en_la_cuen_87cd098d9c7a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_deforestacion_en_la_cuenca_coroico_vl7v1/metadata.json"
    title: "Metadatos de infospie:layer_riesgo_de_deforestacion_en_la_cuenca_coroico_vl7v1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_deforestacion_en_la_cuenca_coroico_vl7v1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo de deforestación en la Cuenca Coroico"
    alt_label:
      - "infospie:layer_riesgo_de_deforestacion_en_la_cuenca_coroico_vl7v1"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_en_la_cuen_87cd098d9c7a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_en_la_cuen_87cd098d9c7a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 301338
      sha256: "2617207e9efb92101d881a6fe14fed198ffcbfd6a8bb28609f26b4adf840946a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_en_la_cuen_87cd098d9c7a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1137166
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_en_la_cuen_87cd098d9c7a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 183744
      sha256: "0d53b45f996301d6728bd1c9dd2fa55aa6151524dd9990cdd7b8a6020e9f9aa2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_deforestacion_en_la_cuenca_coroico_vl7v1/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_deforestacion_en_la_cuenca_coroico_vl7v1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_deforestacion_en_la_cuenca_coroico_vl7v1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538229, -16.413134, -67.227433, -15.102938]
---

# Riesgo de deforestación en la Cuenca Coroico

El mapa muestra el Riesgo de deforestación en la Cuenca Coroico. Este mapa muestra la distribución del riesgo de deforestación y un análisis en la cuenca del Río Coroico. Clasificado en diferentes niveles de riesgos. La concentración de riesgo alto o muy alto se encuentra ubicado al Noreste y en la parte central de la cuenca. Y el municipio de Tipuani tiene el porcentaje más alto de riesgo con el 37%, mientras que Guanay predomina en riesgo Muy Bajo con el 20%.El mapa es una herramienta para la planificación y gestión ambiental, al destacar las áreas en riesgos que requieren atención prioritaria ante este evento

## Ficha técnica

- **Capa original:** `infospie:layer_riesgo_de_deforestacion_en_la_cuenca_coroico_vl7v1`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_en_la_cuen_87cd098d9c7a`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_en_la_cuen_87cd098d9c7a)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 195
- **Extensión WGS84:** `[-68.538229, -16.413134, -67.227433, -15.102938]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_deforestacion_en_la_cuenca_coroico_vl7v1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_en_la_cuen_87cd098d9c7a) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_deforestacion_en_la_cuen_87cd098d9c7a`).
[^metadata]: Metadatos de infospie:layer_riesgo_de_deforestacion_en_la_cuenca_coroico_vl7v1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_deforestacion_en_la_cuenca_coroico_vl7v1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_deforestacion_en_la_cuenca_coroico_vl7v1/datapackage.json`).
