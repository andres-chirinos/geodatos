---
type: "Dataset"
title: "Cobertura y Uso Actual de la Tierra - Departamento de Oruro"
description: "El mapa muestra la cobertura y uso actual de la tierra en el Departamento de Oruro, elaborado a partir de información ráster de la plataforma MapBiomas. La capa identifica la distribución espacial de las principales coberturas y usos del suelo, tales como bosques, áreas agropecuarias, cuerpos de ag…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_3f01e51a749b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_3f01e51a749b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_1ata9/metadata.json"
    title: "Metadatos de infospie:layer_cobertura_y_uso_actual_de_la_tierra__departamento_1ata9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_1ata9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura y Uso Actual de la Tierra - Departamento de Oruro"
    alt_label:
      - "infospie:layer_cobertura_y_uso_actual_de_la_tierra__departamento_1ata9"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_3f01e51a749b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_3f01e51a749b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 48469636
      sha256: "dff65f2310287da85641ed0a84cbd6474d587b5332b04fda0859cf81b9c2db63"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_3f01e51a749b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 642660288
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_3f01e51a749b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 57411494
      sha256: "ae453ccc800d0d439abaeee5f28ebd48d8bef1998f8d33bfaf1405c4619b88bf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_1ata9/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_1ata9/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_1ata9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.146112, -19.886544, -66.089774, -17.32419]
---

# Cobertura y Uso Actual de la Tierra - Departamento de Oruro

El mapa muestra la cobertura y uso actual de la tierra en el Departamento de Oruro, elaborado a partir de información ráster de la plataforma MapBiomas. La capa identifica la distribución espacial de las principales coberturas y usos del suelo, tales como bosques, áreas agropecuarias, cuerpos de agua, vegetación natural y áreas urbanizadas, constituyéndose en un insumo para el análisis de cambios de uso del suelo, la planificación territorial y la gestión sostenible de los recursos naturales.

## Ficha técnica

- **Capa original:** `infospie:layer_cobertura_y_uso_actual_de_la_tierra__departamento_1ata9`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_3f01e51a749b`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_3f01e51a749b)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 700902
- **Extensión WGS84:** `[-69.146112, -19.886544, -66.089774, -17.32419]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_1ata9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_3f01e51a749b) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_3f01e51a749b`).
[^metadata]: Metadatos de infospie:layer_cobertura_y_uso_actual_de_la_tierra__departamento_1ata9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_1ata9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_1ata9/datapackage.json`).
