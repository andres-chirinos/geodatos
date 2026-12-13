---
type: "Dataset"
title: "Áreas con Vegetación del Municipio de Montero - PTDI"
description: "El mapa describe las áreas de vegetación en el municipio de Montero, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_vegetacion_del_municipio_392c765ea4d2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_vegetacion_del_municipio_392c765ea4d2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_con_vegetacion_del_municipio_de_montero_pt_jrbs0i/metadata.json"
    title: "Metadatos de infospie:layer_areas_con_vegetacion_del_municipio_de_montero__pt_jrbs0i en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_con_vegetacion_del_municipio_de_montero_pt_jrbs0i/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas con Vegetación del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_areas_con_vegetacion_del_municipio_de_montero__pt_jrbs0i"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_vegetacion_del_municipio_392c765ea4d2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_vegetacion_del_municipio_392c765ea4d2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 519932
      sha256: "f8de51b2e7f612033c10f318f4b091709de745db7617504c73867d30124e0fb9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_vegetacion_del_municipio_392c765ea4d2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2553289
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_vegetacion_del_municipio_392c765ea4d2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 553149
      sha256: "02a7b1421b189ca6cabae9ec539b2f5b318718f0339240f2cac7b29f814437e5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_con_vegetacion_del_municipio_de_montero_pt_jrbs0i/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_con_vegetacion_del_municipio_de_montero_pt_jrbs0i/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_con_vegetacion_del_municipio_de_montero_pt_jrbs0i/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.335664, -17.426957, -63.128168, -17.254598]
---

# Áreas con Vegetación del Municipio de Montero - PTDI

El mapa describe las áreas de vegetación en el municipio de Montero, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_areas_con_vegetacion_del_municipio_de_montero__pt_jrbs0i`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_vegetacion_del_municipio_392c765ea4d2`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_vegetacion_del_municipio_392c765ea4d2)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3311
- **Extensión WGS84:** `[-63.335664, -17.426957, -63.128168, -17.254598]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_con_vegetacion_del_municipio_de_montero_pt_jrbs0i/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_vegetacion_del_municipio_392c765ea4d2) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_con_vegetacion_del_municipio_392c765ea4d2`).
[^metadata]: Metadatos de infospie:layer_areas_con_vegetacion_del_municipio_de_montero__pt_jrbs0i en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_con_vegetacion_del_municipio_de_montero_pt_jrbs0i/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_con_vegetacion_del_municipio_de_montero_pt_jrbs0i/datapackage.json`).
