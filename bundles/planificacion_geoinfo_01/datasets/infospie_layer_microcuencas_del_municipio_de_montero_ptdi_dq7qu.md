---
type: "Dataset"
title: "Microcuencas del Municipio de Montero - PTDI"
description: "El mapa muestra la clasificación por microcuencas presentes en el municipio de Montero, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_microcuencas_del_municipio_de_montero_ptdi_dq7qu"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_microcuencas_del_municipio_de_montero_ptdi_dq7qu)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_microcuencas_del_municipio_de_montero_ptdi_dq7qu/metadata.json"
    title: "Metadatos de infospie:layer_microcuencas_del_municipio_de_montero__ptdi_dq7qu en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_microcuencas_del_municipio_de_montero_ptdi_dq7qu/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Microcuencas del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_microcuencas_del_municipio_de_montero__ptdi_dq7qu"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_microcuencas_del_municipio_de_montero_ptdi_dq7qu"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_microcuencas_del_municipio_de_montero_ptdi_dq7qu/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 42245
      sha256: "99ebec7386d929e57dd1fcbb5b3a1b8a4e3500c902e1d8639bb152f7f340912a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_microcuencas_del_municipio_de_montero_ptdi_dq7qu/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 159949
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_microcuencas_del_municipio_de_montero_ptdi_dq7qu/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 53268
      sha256: "7b150076975e2ad3816ab92d0d62a8d5810e0e927e72bd67261acfe5849f97cc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_microcuencas_del_municipio_de_montero_ptdi_dq7qu/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_microcuencas_del_municipio_de_montero_ptdi_dq7qu/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_microcuencas_del_municipio_de_montero_ptdi_dq7qu/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.335633, -17.426975, -63.128178, -17.254645]
---

# Microcuencas del Municipio de Montero - PTDI

El mapa muestra la clasificación por microcuencas presentes en el municipio de Montero, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_microcuencas_del_municipio_de_montero__ptdi_dq7qu`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_microcuencas_del_municipio_de_montero_ptdi_dq7qu`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_microcuencas_del_municipio_de_montero_ptdi_dq7qu)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-63.335633, -17.426975, -63.128178, -17.254645]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_microcuencas_del_municipio_de_montero_ptdi_dq7qu/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_microcuencas_del_municipio_de_montero_ptdi_dq7qu) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_microcuencas_del_municipio_de_montero_ptdi_dq7qu`).
[^metadata]: Metadatos de infospie:layer_microcuencas_del_municipio_de_montero__ptdi_dq7qu en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_microcuencas_del_municipio_de_montero_ptdi_dq7qu/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_microcuencas_del_municipio_de_montero_ptdi_dq7qu/datapackage.json`).
