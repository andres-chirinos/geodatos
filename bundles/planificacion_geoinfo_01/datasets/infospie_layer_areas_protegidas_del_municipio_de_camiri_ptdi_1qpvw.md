---
type: "Dataset"
title: "Áreas Protegidas del Municipio de Camiri - PTDI"
description: "El mapa muestra la ubicación de las áreas protegidas en el municipio de Camiri, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_del_municipio_de_20288831bdfa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_del_municipio_de_20288831bdfa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_del_municipio_de_camiri_ptdi_1qpvw/metadata.json"
    title: "Metadatos de infospie:layer_areas_protegidas_del_municipio_de_camiri__ptdi_1qpvw en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_del_municipio_de_camiri_ptdi_1qpvw/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas Protegidas del Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_areas_protegidas_del_municipio_de_camiri__ptdi_1qpvw"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_del_municipio_de_20288831bdfa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_del_municipio_de_20288831bdfa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5806
      sha256: "55e1f749f7008a70a4d178875b9680824671ba62d3fddcfe62bacac5f152e479"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_del_municipio_de_20288831bdfa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6576
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_del_municipio_de_20288831bdfa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25372
      sha256: "6eac45057e575da973fe8320f007b343d5c848befefbd3763bf31f65d74577cc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_del_municipio_de_camiri_ptdi_1qpvw/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_del_municipio_de_camiri_ptdi_1qpvw/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_del_municipio_de_camiri_ptdi_1qpvw/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.646776, -20.229044, -63.54091, -19.904901]
---

# Áreas Protegidas del Municipio de Camiri - PTDI

El mapa muestra la ubicación de las áreas protegidas en el municipio de Camiri, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_areas_protegidas_del_municipio_de_camiri__ptdi_1qpvw`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_del_municipio_de_20288831bdfa`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_del_municipio_de_20288831bdfa)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-63.646776, -20.229044, -63.54091, -19.904901]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_del_municipio_de_camiri_ptdi_1qpvw/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_del_municipio_de_20288831bdfa) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_protegidas_del_municipio_de_20288831bdfa`).
[^metadata]: Metadatos de infospie:layer_areas_protegidas_del_municipio_de_camiri__ptdi_1qpvw en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_del_municipio_de_camiri_ptdi_1qpvw/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_protegidas_del_municipio_de_camiri_ptdi_1qpvw/datapackage.json`).
