---
type: "Dataset"
title: "Infoturs a Nivel Nacional"
description: "El mapa presenta las ubicaciones de los 23 INFOTURS a nivel nacional, cada uno de los cuales dispone de un centro de información turística que proporcionan detalles completos sobre transporte, restaurantes, opciones de alojamiento y agencias de turismo acreditadas para los diversos tours disponible…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_infoturs_a_nivel_nacional_xfvhl"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_infoturs_a_nivel_nacional_xfvhl)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_infoturs_a_nivel_nacional_xfvhl/metadata.json"
    title: "Metadatos de infospie:layer_infoturs_a_nivel_nacional_xfvhl en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_infoturs_a_nivel_nacional_xfvhl/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Infoturs a Nivel Nacional"
    alt_label:
      - "infospie:layer_infoturs_a_nivel_nacional_xfvhl"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_infoturs_a_nivel_nacional_xfvhl"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_infoturs_a_nivel_nacional_xfvhl/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10161
      sha256: "9b56048c72a6d64fa7ce6ac76f3b26435cf518763441919cdef3da0a1016b43b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_infoturs_a_nivel_nacional_xfvhl/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19293
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_infoturs_a_nivel_nacional_xfvhl/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19378
      sha256: "6e0ed8d1f746bae53f157f807a9464ade6d4d4028fd9f14f6221c645c32dad4c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_infoturs_a_nivel_nacional_xfvhl/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_infoturs_a_nivel_nacional_xfvhl/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_infoturs_a_nivel_nacional_xfvhl/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.149653, -21.547121, -63.140796, -14.836763]
---

# Infoturs a Nivel Nacional

El mapa presenta las ubicaciones de los 23 INFOTURS a nivel nacional, cada uno de los cuales dispone de un centro de información turística que proporcionan detalles completos sobre transporte, restaurantes, opciones de alojamiento y agencias de turismo acreditadas para los diversos tours disponibles.

## Ficha técnica

- **Capa original:** `infospie:layer_infoturs_a_nivel_nacional_xfvhl`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_infoturs_a_nivel_nacional_xfvhl`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_infoturs_a_nivel_nacional_xfvhl)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 23
- **Extensión WGS84:** `[-68.149653, -21.547121, -63.140796, -14.836763]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_infoturs_a_nivel_nacional_xfvhl/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_infoturs_a_nivel_nacional_xfvhl) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_infoturs_a_nivel_nacional_xfvhl`).
[^metadata]: Metadatos de infospie:layer_infoturs_a_nivel_nacional_xfvhl en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_infoturs_a_nivel_nacional_xfvhl/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_infoturs_a_nivel_nacional_xfvhl/datapackage.json`).
