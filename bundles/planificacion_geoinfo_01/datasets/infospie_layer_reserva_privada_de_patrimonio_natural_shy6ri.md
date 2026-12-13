---
type: "Dataset"
title: "Reserva Privada de Patrimonio Natural"
description: "El mapa presenta información geoespacial de las Reservas Privadas del Patrimonio Natural (RPPN)"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_privada_de_patrimonio_natural_shy6ri"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_privada_de_patrimonio_natural_shy6ri)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_reserva_privada_de_patrimonio_natural_shy6ri/metadata.json"
    title: "Metadatos de infospie:layer_reserva_privada_de_patrimonio_natural_shy6ri en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_reserva_privada_de_patrimonio_natural_shy6ri/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Reserva Privada de Patrimonio Natural"
    alt_label:
      - "infospie:layer_reserva_privada_de_patrimonio_natural_shy6ri"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_privada_de_patrimonio_natural_shy6ri"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_privada_de_patrimonio_natural_shy6ri/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 87450
      sha256: "af0dbd4ac6e232588989baeab8d4d12a8e3d7d558ea63e749f42df2602f4272a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_privada_de_patrimonio_natural_shy6ri/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 267539
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_privada_de_patrimonio_natural_shy6ri/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38582
      sha256: "08b0d64082d5dd2a5ab02cdffa12a82c4af9c1e97f5306b4f26fc2d5cae237cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_reserva_privada_de_patrimonio_natural_shy6ri/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_reserva_privada_de_patrimonio_natural_shy6ri/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_reserva_privada_de_patrimonio_natural_shy6ri/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.545295, -22.241766, -60.315284, -12.519177]
---

# Reserva Privada de Patrimonio Natural

El mapa presenta información geoespacial de las Reservas Privadas del Patrimonio Natural (RPPN)

## Ficha técnica

- **Capa original:** `infospie:layer_reserva_privada_de_patrimonio_natural_shy6ri`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_privada_de_patrimonio_natural_shy6ri`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_privada_de_patrimonio_natural_shy6ri)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 98
- **Extensión WGS84:** `[-68.545295, -22.241766, -60.315284, -12.519177]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_reserva_privada_de_patrimonio_natural_shy6ri/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_privada_de_patrimonio_natural_shy6ri) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_privada_de_patrimonio_natural_shy6ri`).
[^metadata]: Metadatos de infospie:layer_reserva_privada_de_patrimonio_natural_shy6ri en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_reserva_privada_de_patrimonio_natural_shy6ri/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_reserva_privada_de_patrimonio_natural_shy6ri/datapackage.json`).
