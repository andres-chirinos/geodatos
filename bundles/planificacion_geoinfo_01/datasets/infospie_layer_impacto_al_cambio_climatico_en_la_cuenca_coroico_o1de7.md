---
type: "Dataset"
title: "Impacto al cambio climático en la Cuenca Coroico"
description: "El mapa muestra el Impacto al cambio climático en la Cuenca Coroico. El mapa de impacto es una herramienta fundamental para la toma de decisiones. Al integrar la información de los tres mapas anteriores, permite identificar las áreas más vulnerables y priorizar las intervenciones. Las estrategias d…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_impacto_al_cambio_climatico_en_la_ae96c9352649"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_impacto_al_cambio_climatico_en_la_ae96c9352649)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_impacto_al_cambio_climatico_en_la_cuenca_coroico_o1de7/metadata.json"
    title: "Metadatos de infospie:layer_impacto_al_cambio_climatico_en_la_cuenca_coroico_o1de7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_impacto_al_cambio_climatico_en_la_cuenca_coroico_o1de7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Impacto al cambio climático en la Cuenca Coroico"
    alt_label:
      - "infospie:layer_impacto_al_cambio_climatico_en_la_cuenca_coroico_o1de7"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_impacto_al_cambio_climatico_en_la_ae96c9352649"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_impacto_al_cambio_climatico_en_la_ae96c9352649/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 278018
      sha256: "5471eda448c3e7be9514a25b8885f01c83021d04f17e52f019a0c949de3bf340"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_impacto_al_cambio_climatico_en_la_ae96c9352649/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1112145
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_impacto_al_cambio_climatico_en_la_ae96c9352649/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 162603
      sha256: "3ba7c40c522bc88aca4541f1c2e784cbfcc1683d61306d0526306fce840492e5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_impacto_al_cambio_climatico_en_la_cuenca_coroico_o1de7/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_impacto_al_cambio_climatico_en_la_cuenca_coroico_o1de7/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_impacto_al_cambio_climatico_en_la_cuenca_coroico_o1de7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538229, -16.413134, -67.227433, -15.102888]
---

# Impacto al cambio climático en la Cuenca Coroico

El mapa muestra el Impacto al cambio climático en la Cuenca Coroico. El mapa de impacto es una herramienta fundamental para la toma de decisiones. Al integrar la información de los tres mapas anteriores, permite identificar las áreas más vulnerables y priorizar las intervenciones. Las estrategias de adaptación y mitigación deben enfocarse en reducir la exposición a los riesgos, fortalecer la resiliencia de los ecosistemas y aumentar la capacidad de adaptación de las comunidades, especialmente en los municipios de Teoponte, Guanay y Caranavi. Este análisis integral proporciona una base sólida para la planificación y la gestión del territorio frente al cambio climático en la cuenca del río Coroico.

## Ficha técnica

- **Capa original:** `infospie:layer_impacto_al_cambio_climatico_en_la_cuenca_coroico_o1de7`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_impacto_al_cambio_climatico_en_la_ae96c9352649`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_impacto_al_cambio_climatico_en_la_ae96c9352649)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 233
- **Extensión WGS84:** `[-68.538229, -16.413134, -67.227433, -15.102888]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_impacto_al_cambio_climatico_en_la_cuenca_coroico_o1de7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_impacto_al_cambio_climatico_en_la_ae96c9352649) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_impacto_al_cambio_climatico_en_la_ae96c9352649`).
[^metadata]: Metadatos de infospie:layer_impacto_al_cambio_climatico_en_la_cuenca_coroico_o1de7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_impacto_al_cambio_climatico_en_la_cuenca_coroico_o1de7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_impacto_al_cambio_climatico_en_la_cuenca_coroico_o1de7/datapackage.json`).
