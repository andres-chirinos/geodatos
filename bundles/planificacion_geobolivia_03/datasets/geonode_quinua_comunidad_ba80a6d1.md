---
type: "Dataset"
title: "Quinua comunidad"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_quinua_comunidad_ba80a6d1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_quinua_comunidad_ba80a6d1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_comunidad_ba80a6d1/metadata.json"
    title: "Metadatos de geonode:quinua_comunidad_ba80a6d1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_comunidad_ba80a6d1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Quinua comunidad"
    alt_label:
      - "geonode:quinua_comunidad_ba80a6d1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_quinua_comunidad_ba80a6d1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_quinua_comunidad_ba80a6d1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 303864
      sha256: "dc9d79014875c6d5ffb7cc939244733943fae51e45b8d470abf07b93474dc9ac"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_quinua_comunidad_ba80a6d1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1886755
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_quinua_comunidad_ba80a6d1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 286646
      sha256: "e13277f70b7dc0c1aa07a6e240ed74c50a32b818a4cdefeff358ba6247ae0b1a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_comunidad_ba80a6d1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_comunidad_ba80a6d1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_comunidad_ba80a6d1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.329632, -22.183892, -63.028993, -15.253913]
---

# Quinua comunidad

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:quinua_comunidad_ba80a6d1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_quinua_comunidad_ba80a6d1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_quinua_comunidad_ba80a6d1)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3561
- **Extensión WGS84:** `[-69.329632, -22.183892, -63.028993, -15.253913]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_comunidad_ba80a6d1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_quinua_comunidad_ba80a6d1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_quinua_comunidad_ba80a6d1`).
[^metadata]: Metadatos de geonode:quinua_comunidad_ba80a6d1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_comunidad_ba80a6d1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_quinua_comunidad_ba80a6d1/datapackage.json`).
