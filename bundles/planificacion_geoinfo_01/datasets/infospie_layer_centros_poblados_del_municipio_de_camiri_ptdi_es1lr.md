---
type: "Dataset"
title: "Centros Poblados del Municipio de Camiri - PTDI"
description: "El mapa muestra los centros poblados del municipio de Camiri en la provincia Cordillera del departamento de Santa Cruz, en base al PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_9753a7fcfbca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_9753a7fcfbca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_poblados_del_municipio_de_camiri_ptdi_es1lr/metadata.json"
    title: "Metadatos de infospie:layer_centros_poblados_del_municipio_de_camiri__ptdi_es1lr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_poblados_del_municipio_de_camiri_ptdi_es1lr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros Poblados del Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_centros_poblados_del_municipio_de_camiri__ptdi_es1lr"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_9753a7fcfbca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_9753a7fcfbca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5223
      sha256: "c31191efc623ff5eeb8ee6642d073e0e3019979f7b055406aadbcdcade340ab0"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_9753a7fcfbca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12974
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_9753a7fcfbca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23914
      sha256: "432db91f1cbbc9faed72d623d8d134de0004c56afc49a16431ff133221eb6af1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_poblados_del_municipio_de_camiri_ptdi_es1lr/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_poblados_del_municipio_de_camiri_ptdi_es1lr/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_poblados_del_municipio_de_camiri_ptdi_es1lr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.684582, -20.237753, -63.394426, -19.946557]
---

# Centros Poblados del Municipio de Camiri - PTDI

El mapa muestra los centros poblados del municipio de Camiri en la provincia Cordillera del departamento de Santa Cruz, en base al PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_centros_poblados_del_municipio_de_camiri__ptdi_es1lr`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_9753a7fcfbca`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_9753a7fcfbca)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 35
- **Extensión WGS84:** `[-63.684582, -20.237753, -63.394426, -19.946557]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_poblados_del_municipio_de_camiri_ptdi_es1lr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_9753a7fcfbca) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_centros_poblados_del_municipio_de_9753a7fcfbca`).
[^metadata]: Metadatos de infospie:layer_centros_poblados_del_municipio_de_camiri__ptdi_es1lr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_poblados_del_municipio_de_camiri_ptdi_es1lr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_centros_poblados_del_municipio_de_camiri_ptdi_es1lr/datapackage.json`).
