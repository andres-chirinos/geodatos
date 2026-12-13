---
type: "Dataset"
title: "Deforestación 2022"
description: "El mapa presenta la superficie en hectáreas (ha) de deforestación en el año 2022, con el fin de realizar un seguimiento y monitoreo de la pérdida de bosque en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2022_24nyp"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2022_24nyp)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2022_24nyp/metadata.json"
    title: "Metadatos de infospie:layer_deforestacion_2022_24nyp en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2022_24nyp/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Deforestación 2022"
    alt_label:
      - "infospie:layer_deforestacion_2022_24nyp"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2022_24nyp"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2022_24nyp/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6322704
      sha256: "7874d0183f14af168479d64c78ad0ba2f9ece5ac42d26ec1f0c1dce7971f1aea"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2022_24nyp/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 63821494
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2022_24nyp/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4216311
      sha256: "404480220c1ec2f8bfda4d49dae895b341a4b4f32efcb34575f34ee9653c85d2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2022_24nyp/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2022_24nyp/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2022_24nyp/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567602, -22.837532, -57.506911, -9.831162]
---

# Deforestación 2022

El mapa presenta la superficie en hectáreas (ha) de deforestación en el año 2022, con el fin de realizar un seguimiento y monitoreo de la pérdida de bosque en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_deforestacion_2022_24nyp`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2022_24nyp`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2022_24nyp)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32520
- **Extensión WGS84:** `[-69.567602, -22.837532, -57.506911, -9.831162]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2022_24nyp/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2022_24nyp) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2022_24nyp`).
[^metadata]: Metadatos de infospie:layer_deforestacion_2022_24nyp en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2022_24nyp/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2022_24nyp/datapackage.json`).
