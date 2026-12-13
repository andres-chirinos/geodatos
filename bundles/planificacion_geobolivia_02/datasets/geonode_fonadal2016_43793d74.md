---
type: "Dataset"
title: "Fonadal2016"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_fonadal2016_43793d74"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_fonadal2016_43793d74)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fonadal2016_43793d74/metadata.json"
    title: "Metadatos de geonode:fonadal2016_43793d74 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fonadal2016_43793d74/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Fonadal2016"
    alt_label:
      - "geonode:fonadal2016_43793d74"
      - "geodatosbolivia_planificacion_geobolivia_geonode_fonadal2016_43793d74"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_fonadal2016_43793d74/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15917
      sha256: "d39790154dc8a4e8ec93c042b8a8626073cbb3658fe68fc21b651de54d8974cf"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_fonadal2016_43793d74/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 62133
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_fonadal2016_43793d74/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38906
      sha256: "9b09ab58f97a67f9068929f2cbf5acad2ffd594c93485fe15095c15721c620da"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fonadal2016_43793d74/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fonadal2016_43793d74/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fonadal2016_43793d74/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.110341, -17.329768, -64.273129, -15.559086]
---

# Fonadal2016

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:fonadal2016_43793d74`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_fonadal2016_43793d74`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_fonadal2016_43793d74)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 103
- **Extensión WGS84:** `[-68.110341, -17.329768, -64.273129, -15.559086]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fonadal2016_43793d74/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_fonadal2016_43793d74) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_fonadal2016_43793d74`).
[^metadata]: Metadatos de geonode:fonadal2016_43793d74 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fonadal2016_43793d74/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_fonadal2016_43793d74/datapackage.json`).
