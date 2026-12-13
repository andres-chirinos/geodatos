---
type: "Dataset"
title: "Cobertura de saneamiento por municipio del 2023"
description: "El mapa presenta la cobertura de saneamiento por municipio, actualizado a noviembre de 2023."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_a9033f190429"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_a9033f190429)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_municipio_del_2023_q9o56/metadata.json"
    title: "Metadatos de infospie:layer_cobertura_de_saneamiento_por_municipio_del_2023_q9o56 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_municipio_del_2023_q9o56/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de saneamiento por municipio del 2023"
    alt_label:
      - "infospie:layer_cobertura_de_saneamiento_por_municipio_del_2023_q9o56"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_a9033f190429"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_a9033f190429/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7549163
      sha256: "df309f71e1fd25cd89eaf7aa5340dd81b562917f99ca761205693fc4ffe35639"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_a9033f190429/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25209249
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_a9033f190429/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1895052
      sha256: "513c1a989a714fd8e382f0462a9ea71c7dc3a86d8d8bac2d2ef5ef9d4ae3c2af"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_municipio_del_2023_q9o56/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_municipio_del_2023_q9o56/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_municipio_del_2023_q9o56/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Cobertura de saneamiento por municipio del 2023

El mapa presenta la cobertura de saneamiento por municipio, actualizado a noviembre de 2023.

## Ficha técnica

- **Capa original:** `infospie:layer_cobertura_de_saneamiento_por_municipio_del_2023_q9o56`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_a9033f190429`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_a9033f190429)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 349
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_municipio_del_2023_q9o56/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_a9033f190429) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_saneamiento_por_munic_a9033f190429`).
[^metadata]: Metadatos de infospie:layer_cobertura_de_saneamiento_por_municipio_del_2023_q9o56 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_municipio_del_2023_q9o56/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_saneamiento_por_municipio_del_2023_q9o56/datapackage.json`).
