---
type: "Dataset"
title: "Centros educativos del Municipio de Montero - PTDI"
description: "El mapa describe los tipos de centros educativos en el municipio de Montero, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_c1348b721180"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_c1348b721180)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_educativos_del_municipio_de_montero_ptdi_3t73s/metadata.json"
    title: "Metadatos de infospie:layer_centros_educativos_del_municipio_de_montero__ptdi_3t73s en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_educativos_del_municipio_de_montero_ptdi_3t73s/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros educativos del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_centros_educativos_del_municipio_de_montero__ptdi_3t73s"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_c1348b721180"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_c1348b721180/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8698
      sha256: "da78c32863718aec03d5c27755b5cec9951260492b3325eb88a3a32ad4d2dea5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_c1348b721180/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29139
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_c1348b721180/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20909
      sha256: "cabf243005ebba044229b40ed11f3434253afa2a9f1fc17880e22ddd814455f3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_educativos_del_municipio_de_montero_ptdi_3t73s/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_educativos_del_municipio_de_montero_ptdi_3t73s/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_educativos_del_municipio_de_montero_ptdi_3t73s/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.291813, -17.390331, -63.220059, -17.283252]
---

# Centros educativos del Municipio de Montero - PTDI

El mapa describe los tipos de centros educativos en el municipio de Montero, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_centros_educativos_del_municipio_de_montero__ptdi_3t73s`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_c1348b721180`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_c1348b721180)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 67
- **Extensión WGS84:** `[-63.291813, -17.390331, -63.220059, -17.283252]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_educativos_del_municipio_de_montero_ptdi_3t73s/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_c1348b721180) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_c1348b721180`).
[^metadata]: Metadatos de infospie:layer_centros_educativos_del_municipio_de_montero__ptdi_3t73s en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_educativos_del_municipio_de_montero_ptdi_3t73s/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_educativos_del_municipio_de_montero_ptdi_3t73s/datapackage.json`).
