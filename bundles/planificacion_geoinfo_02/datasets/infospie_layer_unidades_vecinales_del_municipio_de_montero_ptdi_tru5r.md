---
type: "Dataset"
title: "Unidades Vecinales del Municipio de Montero - PTDI"
description: "El mapa muestra la distribución de unidades vecinales dentro del área urbana en el municipio de Montero, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_vecinales_del_municipio_d_5c074d982457"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_vecinales_del_municipio_d_5c074d982457)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_vecinales_del_municipio_de_montero_ptdi_tru5r/metadata.json"
    title: "Metadatos de infospie:layer_unidades_vecinales_del_municipio_de_montero__ptdi_tru5r en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_vecinales_del_municipio_de_montero_ptdi_tru5r/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades Vecinales del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_unidades_vecinales_del_municipio_de_montero__ptdi_tru5r"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_vecinales_del_municipio_d_5c074d982457"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_vecinales_del_municipio_d_5c074d982457/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 43373
      sha256: "cd3a117bb616f689dcc4d46445d978c3aae24ff79a798b49308020804ef9fa28"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_vecinales_del_municipio_d_5c074d982457/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 122237
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_vecinales_del_municipio_d_5c074d982457/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42137
      sha256: "3031d43ce47dfb4753635be21123d5e6802f8e2f69bdbdf40c820dc9ae8d109e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_vecinales_del_municipio_de_montero_ptdi_tru5r/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_vecinales_del_municipio_de_montero_ptdi_tru5r/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_vecinales_del_municipio_de_montero_ptdi_tru5r/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.291377, -17.403083, -63.203044, -17.289403]
---

# Unidades Vecinales del Municipio de Montero - PTDI

El mapa muestra la distribución de unidades vecinales dentro del área urbana en el municipio de Montero, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_unidades_vecinales_del_municipio_de_montero__ptdi_tru5r`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_vecinales_del_municipio_d_5c074d982457`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_vecinales_del_municipio_d_5c074d982457)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 82
- **Extensión WGS84:** `[-63.291377, -17.403083, -63.203044, -17.289403]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_vecinales_del_municipio_de_montero_ptdi_tru5r/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_vecinales_del_municipio_d_5c074d982457) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_unidades_vecinales_del_municipio_d_5c074d982457`).
[^metadata]: Metadatos de infospie:layer_unidades_vecinales_del_municipio_de_montero__ptdi_tru5r en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_vecinales_del_municipio_de_montero_ptdi_tru5r/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_unidades_vecinales_del_municipio_de_montero_ptdi_tru5r/datapackage.json`).
