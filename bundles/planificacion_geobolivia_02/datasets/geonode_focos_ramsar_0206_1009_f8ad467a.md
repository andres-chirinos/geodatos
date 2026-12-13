---
type: "Dataset"
title: "Focos ramsar 0206 1009"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_1009_f8ad467a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_1009_f8ad467a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ramsar_0206_1009_f8ad467a/metadata.json"
    title: "Metadatos de geonode:focos_ramsar_0206_1009_f8ad467a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ramsar_0206_1009_f8ad467a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Focos ramsar 0206 1009"
    alt_label:
      - "geonode:focos_ramsar_0206_1009_f8ad467a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_1009_f8ad467a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_1009_f8ad467a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19089
      sha256: "f330d810caf8deceb1868f7daad3e21592a6c77b442812316d6a9981bd0054a2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_1009_f8ad467a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 101865
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_1009_f8ad467a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35411
      sha256: "cf7f37715495e494a7e749f6a2bcf971c366eae96aa4a0513434b3efcaff3bc0"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ramsar_0206_1009_f8ad467a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ramsar_0206_1009_f8ad467a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ramsar_0206_1009_f8ad467a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.11569, -21.90932, -57.73134, -10.66475]
---

# Focos ramsar 0206 1009

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:focos_ramsar_0206_1009_f8ad467a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_1009_f8ad467a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_1009_f8ad467a)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 231
- **Extensión WGS84:** `[-69.11569, -21.90932, -57.73134, -10.66475]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ramsar_0206_1009_f8ad467a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_1009_f8ad467a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_focos_ramsar_0206_1009_f8ad467a`).
[^metadata]: Metadatos de geonode:focos_ramsar_0206_1009_f8ad467a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ramsar_0206_1009_f8ad467a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_focos_ramsar_0206_1009_f8ad467a/datapackage.json`).
