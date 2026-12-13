---
type: "Dataset"
title: "Isoyetas del Municipio de Camiri - PTDI"
description: "El mapa ilustra los valores de precipitación en el municipio de Camiri, representados mediante líneas isoyetas, en base al PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_del_municipio_de_camiri_ptdi_0fj58j"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_del_municipio_de_camiri_ptdi_0fj58j)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isoyetas_del_municipio_de_camiri_ptdi_0fj58j/metadata.json"
    title: "Metadatos de infospie:layer_isoyetas_del_municipio_de_camiri__ptdi_0fj58j en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isoyetas_del_municipio_de_camiri_ptdi_0fj58j/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Isoyetas del Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_isoyetas_del_municipio_de_camiri__ptdi_0fj58j"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_del_municipio_de_camiri_ptdi_0fj58j"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_del_municipio_de_camiri_ptdi_0fj58j/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 46722
      sha256: "601010d0054644c79378cbafc55a9c0109272f20150aeaab3027fb5bc67ad179"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_del_municipio_de_camiri_ptdi_0fj58j/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 116766
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_del_municipio_de_camiri_ptdi_0fj58j/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46663
      sha256: "42227be12c5712dada04b18e8b2b1f4b70018e7859b7332c6fd44879218d60ab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isoyetas_del_municipio_de_camiri_ptdi_0fj58j/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isoyetas_del_municipio_de_camiri_ptdi_0fj58j/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isoyetas_del_municipio_de_camiri_ptdi_0fj58j/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.69174, -20.213603, -63.299661, -19.863253]
---

# Isoyetas del Municipio de Camiri - PTDI

El mapa ilustra los valores de precipitación en el municipio de Camiri, representados mediante líneas isoyetas, en base al PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_isoyetas_del_municipio_de_camiri__ptdi_0fj58j`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_del_municipio_de_camiri_ptdi_0fj58j`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_del_municipio_de_camiri_ptdi_0fj58j)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-63.69174, -20.213603, -63.299661, -19.863253]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isoyetas_del_municipio_de_camiri_ptdi_0fj58j/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_del_municipio_de_camiri_ptdi_0fj58j) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_del_municipio_de_camiri_ptdi_0fj58j`).
[^metadata]: Metadatos de infospie:layer_isoyetas_del_municipio_de_camiri__ptdi_0fj58j en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isoyetas_del_municipio_de_camiri_ptdi_0fj58j/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isoyetas_del_municipio_de_camiri_ptdi_0fj58j/datapackage.json`).
