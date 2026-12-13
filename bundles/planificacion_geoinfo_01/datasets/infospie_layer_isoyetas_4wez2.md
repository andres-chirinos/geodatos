---
type: "Dataset"
title: "Isoyetas"
description: "El mapa muestra los valores de precipitación a nivel nacional, representados en forma de líneas \"isoyetas”."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_4wez2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_4wez2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isoyetas_4wez2/metadata.json"
    title: "Metadatos de infospie:layer_isoyetas_4wez2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isoyetas_4wez2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Isoyetas"
    alt_label:
      - "infospie:layer_isoyetas_4wez2"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_4wez2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_4wez2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 267094
      sha256: "50b83a1176ee6165f1a6fa3e954e682be008bdefb5572039f6cc38a0ac1c866b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_4wez2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 958902
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_4wez2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 177575
      sha256: "5e296db32329c1d1646f91e9cc45856bc5439b2c33efdbc886cece2469722cf0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isoyetas_4wez2/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isoyetas_4wez2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isoyetas_4wez2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.569568, -22.601835, -57.620172, -10.469232]
---

# Isoyetas

El mapa muestra los valores de precipitación a nivel nacional, representados en forma de líneas "isoyetas”.

## Ficha técnica

- **Capa original:** `infospie:layer_isoyetas_4wez2`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_4wez2`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_4wez2)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2077
- **Extensión WGS84:** `[-69.569568, -22.601835, -57.620172, -10.469232]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isoyetas_4wez2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_4wez2) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_isoyetas_4wez2`).
[^metadata]: Metadatos de infospie:layer_isoyetas_4wez2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isoyetas_4wez2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_isoyetas_4wez2/datapackage.json`).
