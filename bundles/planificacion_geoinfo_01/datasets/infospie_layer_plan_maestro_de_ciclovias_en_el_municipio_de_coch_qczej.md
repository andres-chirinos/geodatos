---
type: "Dataset"
title: "Plan Maestro de Ciclovías en el municipio de Cochabamba - PTDI"
description: "En el mapa se muestra la red de ciclovías, su extensión y conectividad, propuesta en el PTDI 2021-2025 del Municipio de Cochabamba."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_maestro_de_ciclovias_en_el_mu_e5101b48c10c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_maestro_de_ciclovias_en_el_mu_e5101b48c10c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_maestro_de_ciclovias_en_el_municipio_de_coch_qczej/metadata.json"
    title: "Metadatos de infospie:layer_plan_maestro_de_ciclovias_en_el_municipio_de_coch_qczej en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_maestro_de_ciclovias_en_el_municipio_de_coch_qczej/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Maestro de Ciclovías en el municipio de Cochabamba - PTDI"
    alt_label:
      - "infospie:layer_plan_maestro_de_ciclovias_en_el_municipio_de_coch_qczej"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_maestro_de_ciclovias_en_el_mu_e5101b48c10c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_maestro_de_ciclovias_en_el_mu_e5101b48c10c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 86931
      sha256: "5210a629a95726a333e1aca697c2a6b9d9952490d1530d73d68e30f3d2c18580"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_maestro_de_ciclovias_en_el_mu_e5101b48c10c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 263791
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_maestro_de_ciclovias_en_el_mu_e5101b48c10c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 68363
      sha256: "a6cd542f0dd83752afbca2874971f9b200db6887f829832f9d042c2553270587"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_maestro_de_ciclovias_en_el_municipio_de_coch_qczej/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_maestro_de_ciclovias_en_el_municipio_de_coch_qczej/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_maestro_de_ciclovias_en_el_municipio_de_coch_qczej/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.36733, -17.491281, -66.017448, -17.309932]
---

# Plan Maestro de Ciclovías en el municipio de Cochabamba - PTDI

En el mapa se muestra la red de ciclovías, su extensión y conectividad, propuesta en el PTDI 2021-2025 del Municipio de Cochabamba.

## Ficha técnica

- **Capa original:** `infospie:layer_plan_maestro_de_ciclovias_en_el_municipio_de_coch_qczej`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_maestro_de_ciclovias_en_el_mu_e5101b48c10c`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_maestro_de_ciclovias_en_el_mu_e5101b48c10c)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 227
- **Extensión WGS84:** `[-66.36733, -17.491281, -66.017448, -17.309932]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_maestro_de_ciclovias_en_el_municipio_de_coch_qczej/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_maestro_de_ciclovias_en_el_mu_e5101b48c10c) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_plan_maestro_de_ciclovias_en_el_mu_e5101b48c10c`).
[^metadata]: Metadatos de infospie:layer_plan_maestro_de_ciclovias_en_el_municipio_de_coch_qczej en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_maestro_de_ciclovias_en_el_municipio_de_coch_qczej/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_plan_maestro_de_ciclovias_en_el_municipio_de_coch_qczej/datapackage.json`).
