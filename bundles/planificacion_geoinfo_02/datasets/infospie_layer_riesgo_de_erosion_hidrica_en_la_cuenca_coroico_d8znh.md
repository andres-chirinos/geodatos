---
type: "Dataset"
title: "Riesgo de erosión hídrica en la Cuenca Coroico"
description: "El mapa muestra el riesgo de erosión hídrica en la Cuenca Coroico. Este mapa muestra la distribución del riesgo de erosión hídrica en la cuenca del Río Coroico, ubicada en el departamento de La Paz, Bolivia. Las diferentes tonalidades en el mapa indican los niveles de riesgo de erosión hídrica en c…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_en_la_cu_d83a16f1f011"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_en_la_cu_d83a16f1f011)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_erosion_hidrica_en_la_cuenca_coroico_d8znh/metadata.json"
    title: "Metadatos de infospie:layer_riesgo_de_erosion_hidrica_en_la_cuenca_coroico_d8znh en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_erosion_hidrica_en_la_cuenca_coroico_d8znh/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo de erosión hídrica en la Cuenca Coroico"
    alt_label:
      - "infospie:layer_riesgo_de_erosion_hidrica_en_la_cuenca_coroico_d8znh"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_en_la_cu_d83a16f1f011"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_en_la_cu_d83a16f1f011/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 284015
      sha256: "dc09fd3bda6432373fb8dad4ad9b7b6fc56acf0620567392ac7e8110349fe709"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_en_la_cu_d83a16f1f011/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1108264
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_en_la_cu_d83a16f1f011/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 173040
      sha256: "2b4bd8aaac41e5afbd3b5e9d3a14b7c0ca85467975ffbbe8e38bae1d5ad5e5b7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_erosion_hidrica_en_la_cuenca_coroico_d8znh/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_erosion_hidrica_en_la_cuenca_coroico_d8znh/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_erosion_hidrica_en_la_cuenca_coroico_d8znh/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538229, -16.413134, -67.227433, -15.102938]
---

# Riesgo de erosión hídrica en la Cuenca Coroico

El mapa muestra el riesgo de erosión hídrica en la Cuenca Coroico. Este mapa muestra la distribución del riesgo de erosión hídrica en la cuenca del Río Coroico, ubicada en el departamento de La Paz, Bolivia. Las diferentes tonalidades en el mapa indican los niveles de riesgo de erosión hídrica en cada municipio. Las áreas en rojo representan zonas con mayor riesgo de erosión hídrica, mientras que las áreas en verde indican un riesgo menor.
Este mapa combina información geoespacial con datos estadísticos, representando de manera detallada la distribución del riesgo de erosión hídrica en la Cuenca del Río Coroico. La categorización del riesgo se presenta en cinco niveles: muy bajo, bajo, medio, alto y muy alto, lo que permite una interpretación clara y jerarquizada de las áreas más vulnerables. Dentro del análisis, se destaca el municipio de Teoponte, que enfrenta un 78% de su territorio con riesgo muy alto, evidenciando una alta susceptibilidad a la pérdida de suelos por erosión hídrica.
En contraste, el municipio de Coroico presenta un 9% de su superficie en riesgo muy bajo, indicando condiciones más favorables en términos de estabilidad del suelo.
El mapa sirve para evaluar la vulnerabilidad ambiental y como una herramienta estratégica para la toma de decisiones en la gestión territorial y la planificación del uso de la tierra. Esta información es clave para priorizar intervenciones, como la implementación de prácticas de conservación de suelos, reforestación o gestión sostenible de las actividades agropecuarias, especialmente en las áreas con mayor exposición al riesgo.

## Ficha técnica

- **Capa original:** `infospie:layer_riesgo_de_erosion_hidrica_en_la_cuenca_coroico_d8znh`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_en_la_cu_d83a16f1f011`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_en_la_cu_d83a16f1f011)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 706
- **Extensión WGS84:** `[-68.538229, -16.413134, -67.227433, -15.102938]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_erosion_hidrica_en_la_cuenca_coroico_d8znh/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_en_la_cu_d83a16f1f011) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_en_la_cu_d83a16f1f011`).
[^metadata]: Metadatos de infospie:layer_riesgo_de_erosion_hidrica_en_la_cuenca_coroico_d8znh en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_erosion_hidrica_en_la_cuenca_coroico_d8znh/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_erosion_hidrica_en_la_cuenca_coroico_d8znh/datapackage.json`).
