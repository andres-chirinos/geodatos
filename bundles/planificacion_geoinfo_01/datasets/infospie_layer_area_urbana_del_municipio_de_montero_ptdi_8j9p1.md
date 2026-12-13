---
type: "Dataset"
title: "Área Urbana del Municipio de Montero - PTDI"
description: "El mapa muestra el área urbana del municipio de Montero, cuya información se apoya en la Resolución Suprema Nº 12190 y la O.M. Nº 001/2014, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_area_urbana_del_municipio_de_montero_ptdi_8j9p1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_area_urbana_del_municipio_de_montero_ptdi_8j9p1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_urbana_del_municipio_de_montero_ptdi_8j9p1/metadata.json"
    title: "Metadatos de infospie:layer_area_urbana_del_municipio_de_montero__ptdi_8j9p1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_urbana_del_municipio_de_montero_ptdi_8j9p1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Urbana del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_area_urbana_del_municipio_de_montero__ptdi_8j9p1"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_area_urbana_del_municipio_de_montero_ptdi_8j9p1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_area_urbana_del_municipio_de_montero_ptdi_8j9p1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5548
      sha256: "726dade23f7ba791c0c875b8676d7d9dbee053782fb1d2b4cc7a605b395aeb34"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_area_urbana_del_municipio_de_montero_ptdi_8j9p1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4658
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_area_urbana_del_municipio_de_montero_ptdi_8j9p1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20466
      sha256: "bbcb0d11ce281a6b192441dedacde11d1d0a4336bf32c73fcaa43ced39aa3f89"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_urbana_del_municipio_de_montero_ptdi_8j9p1/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_urbana_del_municipio_de_montero_ptdi_8j9p1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_urbana_del_municipio_de_montero_ptdi_8j9p1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.302683, -17.403721, -63.199999, -17.266579]
---

# Área Urbana del Municipio de Montero - PTDI

El mapa muestra el área urbana del municipio de Montero, cuya información se apoya en la Resolución Suprema Nº 12190 y la O.M. Nº 001/2014, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_area_urbana_del_municipio_de_montero__ptdi_8j9p1`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_area_urbana_del_municipio_de_montero_ptdi_8j9p1`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_area_urbana_del_municipio_de_montero_ptdi_8j9p1)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.302683, -17.403721, -63.199999, -17.266579]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_urbana_del_municipio_de_montero_ptdi_8j9p1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_area_urbana_del_municipio_de_montero_ptdi_8j9p1) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_area_urbana_del_municipio_de_montero_ptdi_8j9p1`).
[^metadata]: Metadatos de infospie:layer_area_urbana_del_municipio_de_montero__ptdi_8j9p1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_urbana_del_municipio_de_montero_ptdi_8j9p1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_area_urbana_del_municipio_de_montero_ptdi_8j9p1/datapackage.json`).
