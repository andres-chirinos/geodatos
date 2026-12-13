---
type: "Dataset"
title: "Ruelliadolichosiphon"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ruelliadolichosiphon_cfed334d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ruelliadolichosiphon_cfed334d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruelliadolichosiphon_cfed334d/metadata.json"
    title: "Metadatos de geonode:ruelliadolichosiphon_cfed334d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruelliadolichosiphon_cfed334d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ruelliadolichosiphon"
    alt_label:
      - "geonode:ruelliadolichosiphon_cfed334d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ruelliadolichosiphon_cfed334d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ruelliadolichosiphon_cfed334d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6578
      sha256: "e4f91e3387f0734204fc1c41cbaac4952a04ae9ede9a3622179c526fe3cf4da5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ruelliadolichosiphon_cfed334d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 98332
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ruelliadolichosiphon_cfed334d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24676
      sha256: "bc348713c4f410b6211d3580b140e92b90a4f6336fb1321c915706e44bab88a1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruelliadolichosiphon_cfed334d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruelliadolichosiphon_cfed334d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruelliadolichosiphon_cfed334d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.558328, -12.724998, -66.499994, -10.524997]
---

# Ruelliadolichosiphon

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:ruelliadolichosiphon_cfed334d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ruelliadolichosiphon_cfed334d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ruelliadolichosiphon_cfed334d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-69.558328, -12.724998, -66.499994, -10.524997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruelliadolichosiphon_cfed334d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ruelliadolichosiphon_cfed334d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ruelliadolichosiphon_cfed334d`).
[^metadata]: Metadatos de geonode:ruelliadolichosiphon_cfed334d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruelliadolichosiphon_cfed334d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ruelliadolichosiphon_cfed334d/datapackage.json`).
