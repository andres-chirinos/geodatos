---
type: "Dataset"
title: "Cobertura y Uso Actual de la Tierra - Departamento de Tarija"
description: "El mapa muestra la cobertura y uso actual de la tierra en el Departamento de Tarija, elaborado a partir de información ráster de la plataforma MapBiomas. La capa identifica la distribución espacial de las principales coberturas y usos del suelo, tales como bosques, áreas agropecuarias, cuerpos de a…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_dba585ef2049"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_dba585ef2049)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_a3gy9l/metadata.json"
    title: "Metadatos de infospie:layer_cobertura_y_uso_actual_de_la_tierra__departamento_a3gy9l en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_a3gy9l/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura y Uso Actual de la Tierra - Departamento de Tarija"
    alt_label:
      - "infospie:layer_cobertura_y_uso_actual_de_la_tierra__departamento_a3gy9l"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_dba585ef2049"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_dba585ef2049/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 30027487
      sha256: "dce8de5efcfd1ab347b445cced915e20d7668a0a2d6f258c98d7d2dfc17a2074"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_dba585ef2049/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 412074684
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_dba585ef2049/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51047610
      sha256: "5c500cdc4fe4ff6d36ae4e80ef7c5797d6388b3096c33162207f0cc39d45e916"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_a3gy9l/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_a3gy9l/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_a3gy9l/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.419811, -22.882785, -62.261065, -20.887178]
---

# Cobertura y Uso Actual de la Tierra - Departamento de Tarija

El mapa muestra la cobertura y uso actual de la tierra en el Departamento de Tarija, elaborado a partir de información ráster de la plataforma MapBiomas. La capa identifica la distribución espacial de las principales coberturas y usos del suelo, tales como bosques, áreas agropecuarias, cuerpos de agua, vegetación natural y áreas urbanizadas, constituyéndose en un insumo para el análisis de cambios de uso del suelo, la planificación territorial y la gestión sostenible de los recursos naturales.

## Ficha técnica

- **Capa original:** `infospie:layer_cobertura_y_uso_actual_de_la_tierra__departamento_a3gy9l`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_dba585ef2049`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_dba585ef2049)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 477188
- **Extensión WGS84:** `[-65.419811, -22.882785, -62.261065, -20.887178]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_a3gy9l/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_dba585ef2049) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_y_uso_actual_de_la_tierr_dba585ef2049`).
[^metadata]: Metadatos de infospie:layer_cobertura_y_uso_actual_de_la_tierra__departamento_a3gy9l en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_a3gy9l/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_y_uso_actual_de_la_tierra_departamento_a3gy9l/datapackage.json`).
