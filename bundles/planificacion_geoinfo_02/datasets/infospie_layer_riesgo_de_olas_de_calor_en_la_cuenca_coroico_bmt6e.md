---
type: "Dataset"
title: "Riesgo de olas de calor en la Cuenca Coroico"
description: "El mapa muestra el Riesgo de olas de calor en la Cuenca Coroico. Este mapa muestra la distribución del riesgo de olas de calor en la cuenca del Río Coroico, ubicada en el departamento de La Paz, Bolivia. Las diferentes tonalidades en el mapa indican los niveles de riesgo de olas de calor en cada mu…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_olas_de_calor_en_la_cuen_475bdf331280"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_olas_de_calor_en_la_cuen_475bdf331280)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_olas_de_calor_en_la_cuenca_coroico_bmt6e/metadata.json"
    title: "Metadatos de infospie:layer_riesgo_de_olas_de_calor_en_la_cuenca_coroico_bmt6e en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_olas_de_calor_en_la_cuenca_coroico_bmt6e/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo de olas de calor en la Cuenca Coroico"
    alt_label:
      - "infospie:layer_riesgo_de_olas_de_calor_en_la_cuenca_coroico_bmt6e"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_olas_de_calor_en_la_cuen_475bdf331280"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_olas_de_calor_en_la_cuen_475bdf331280/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 451621
      sha256: "e3138ad58389978280370ea972bb7eec4d134f306010db9828f75c1a0809476b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_olas_de_calor_en_la_cuen_475bdf331280/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1718382
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_olas_de_calor_en_la_cuen_475bdf331280/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 277641
      sha256: "8980c37f5895743066f7ef3173b391abc89fe78a7c9f1deeebc17f6e6ad7ead1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_olas_de_calor_en_la_cuenca_coroico_bmt6e/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_olas_de_calor_en_la_cuenca_coroico_bmt6e/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_olas_de_calor_en_la_cuenca_coroico_bmt6e/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538204, -16.411877, -67.227432, -15.103105]
---

# Riesgo de olas de calor en la Cuenca Coroico

El mapa muestra el Riesgo de olas de calor en la Cuenca Coroico. Este mapa muestra la distribución del riesgo de olas de calor en la cuenca del Río Coroico, ubicada en el departamento de La Paz, Bolivia. Las diferentes tonalidades en el mapa indican los niveles de riesgo de olas de calor en cada municipio. 
Las áreas más oscuras representan zonas con mayor riesgo de olas de calor, mientras que las áreas más claras indican un riesgo menor.
Los municipios que se encuentran en zonas críticas incluyen a los municipios de Teoponte 78% en riesgo muy alto, Tipuani 50% y Guanay 22%. En riesgo alto destacan Caranavi 32%, Tipuani 31% y Coroico 26%. Los municipios con menor riesgo, como La Paz 25% o Coripata 28% presentan condiciones más favorables.

## Ficha técnica

- **Capa original:** `infospie:layer_riesgo_de_olas_de_calor_en_la_cuenca_coroico_bmt6e`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_olas_de_calor_en_la_cuen_475bdf331280`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_olas_de_calor_en_la_cuen_475bdf331280)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1175
- **Extensión WGS84:** `[-68.538204, -16.411877, -67.227432, -15.103105]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_olas_de_calor_en_la_cuenca_coroico_bmt6e/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_olas_de_calor_en_la_cuen_475bdf331280) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_olas_de_calor_en_la_cuen_475bdf331280`).
[^metadata]: Metadatos de infospie:layer_riesgo_de_olas_de_calor_en_la_cuenca_coroico_bmt6e en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_olas_de_calor_en_la_cuenca_coroico_bmt6e/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_olas_de_calor_en_la_cuenca_coroico_bmt6e/datapackage.json`).
