---
type: "Dataset"
title: "Cobertura y Uso Actual de la Tierra - Departamento de Chuquisaca"
description: "El mapa muestra la cobertura y uso actual de la tierra en el Departamento de Chuquisaca, elaborado a partir de información ráster de la plataforma MapBiomas. La capa identifica la distribución espacial de las principales coberturas y usos del suelo, tales como bosques, áreas agropecuarias, cuerpos…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_7774e4636e76"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_7774e4636e76)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_8e21t/metadata.json"
    title: "Metadatos de infospie:layer_cobertura_y_uso_actual_de_la_tierra__departamento_8e21t en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_8e21t/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura y Uso Actual de la Tierra - Departamento de Chuquisaca"
    alt_label:
      - "infospie:layer_cobertura_y_uso_actual_de_la_tierra__departamento_8e21t"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_7774e4636e76"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_7774e4636e76/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 50114126
      sha256: "6729c97f699aa58053fa781420c29f87344cb9e5dbb66becca632d058299b3b6"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_7774e4636e76/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 500807085
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_7774e4636e76/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 45830790
      sha256: "4b8718218d1759af658c9f00ba4304f44c7ffa8c06ff7b668dff7c957873e830"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_8e21t/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_8e21t/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_8e21t/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.695504, -21.517256, -62.192882, -18.347191]
---

# Cobertura y Uso Actual de la Tierra - Departamento de Chuquisaca

El mapa muestra la cobertura y uso actual de la tierra en el Departamento de Chuquisaca, elaborado a partir de información ráster de la plataforma MapBiomas. La capa identifica la distribución espacial de las principales coberturas y usos del suelo, tales como bosques, áreas agropecuarias, cuerpos de agua, vegetación natural y áreas urbanizadas, constituyéndose en un insumo para el análisis de cambios de uso del suelo, la planificación territorial y la gestión sostenible de los recursos naturales.

## Ficha técnica

- **Capa original:** `infospie:layer_cobertura_y_uso_actual_de_la_tierra__departamento_8e21t`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_7774e4636e76`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_7774e4636e76)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 429
- **Extensión WGS84:** `[-65.695504, -21.517256, -62.192882, -18.347191]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_8e21t/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_7774e4636e76) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_7774e4636e76`).
[^metadata]: Metadatos de infospie:layer_cobertura_y_uso_actual_de_la_tierra__departamento_8e21t en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_8e21t/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_8e21t/datapackage.json`).
