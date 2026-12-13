---
type: "Dataset"
title: "Centros Educativos del Municipio de Camiri - PTDI"
description: "El mapa muestra la clasificación del nivel de educación en los centros educativos en el municipio de Camiri, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_9db7713fa663"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_9db7713fa663)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_educativos_del_municipio_de_camiri_ptdi_hdic5/metadata.json"
    title: "Metadatos de infospie:layer_centros_educativos_del_municipio_de_camiri__ptdi_hdic5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_educativos_del_municipio_de_camiri_ptdi_hdic5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros Educativos del Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_centros_educativos_del_municipio_de_camiri__ptdi_hdic5"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_9db7713fa663"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_9db7713fa663/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4928
      sha256: "4868e905be077d497857f25f3579b8653366b5a714fd9b673ba44e7a1eac42fb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_9db7713fa663/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12019
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_9db7713fa663/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18431
      sha256: "810f7dca166814c407e50fc9837c21a93f87e3cfb509d32de9c8c538664634d3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_educativos_del_municipio_de_camiri_ptdi_hdic5/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_educativos_del_municipio_de_camiri_ptdi_hdic5/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_educativos_del_municipio_de_camiri_ptdi_hdic5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.533221, -20.050833, -63.513004, -20.010037]
---

# Centros Educativos del Municipio de Camiri - PTDI

El mapa muestra la clasificación del nivel de educación en los centros educativos en el municipio de Camiri, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_centros_educativos_del_municipio_de_camiri__ptdi_hdic5`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_9db7713fa663`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_9db7713fa663)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 34
- **Extensión WGS84:** `[-63.533221, -20.050833, -63.513004, -20.010037]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_educativos_del_municipio_de_camiri_ptdi_hdic5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_9db7713fa663) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_educativos_del_municipio_d_9db7713fa663`).
[^metadata]: Metadatos de infospie:layer_centros_educativos_del_municipio_de_camiri__ptdi_hdic5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_educativos_del_municipio_de_camiri_ptdi_hdic5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_educativos_del_municipio_de_camiri_ptdi_hdic5/datapackage.json`).
