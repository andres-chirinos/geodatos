---
type: "Dataset"
title: "Cobertura de saneamiento por municipio del 2024"
description: "El mapa presenta la cobertura de saneamiento por municipio, actualizado al mes de abril del 2024."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_d0c16a06f291"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_d0c16a06f291)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_municipio_del_2024_m9p7c/metadata.json"
    title: "Metadatos de infospie:layer_cobertura_de_saneamiento_por_municipio_del_2024_m9p7c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_municipio_del_2024_m9p7c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de saneamiento por municipio del 2024"
    alt_label:
      - "infospie:layer_cobertura_de_saneamiento_por_municipio_del_2024_m9p7c"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_d0c16a06f291"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_d0c16a06f291/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7346235
      sha256: "5eb87600d4df1212393c5bcecc1023ebbca0e29b06b49b2067d9f6d383206557"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_d0c16a06f291/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23659805
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_d0c16a06f291/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1880004
      sha256: "2519dac6179183ef9f867b779d91146d430280a42495a602b9df552b2521d4cd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_municipio_del_2024_m9p7c/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_municipio_del_2024_m9p7c/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_municipio_del_2024_m9p7c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Cobertura de saneamiento por municipio del 2024

El mapa presenta la cobertura de saneamiento por municipio, actualizado al mes de abril del 2024.

## Ficha técnica

- **Capa original:** `infospie:layer_cobertura_de_saneamiento_por_municipio_del_2024_m9p7c`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_d0c16a06f291`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_d0c16a06f291)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 340
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_municipio_del_2024_m9p7c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_d0c16a06f291) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_d0c16a06f291`).
[^metadata]: Metadatos de infospie:layer_cobertura_de_saneamiento_por_municipio_del_2024_m9p7c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_municipio_del_2024_m9p7c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_municipio_del_2024_m9p7c/datapackage.json`).
