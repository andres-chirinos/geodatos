---
type: "Dataset"
title: "Contaminación Acústica en el Municipio de La Paz (2013)"
description: "Información geoespacial de la identificación de la contaminación acústica en el área urbana del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_acusticowgs84_4b4731cb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_acusticowgs84_4b4731cb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acusticowgs84_4b4731cb/metadata.json"
    title: "Metadatos de geonode:acusticowgs84_4b4731cb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acusticowgs84_4b4731cb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Contaminación Acústica en el Municipio de La Paz (2013)"
    alt_label:
      - "geonode:acusticowgs84_4b4731cb"
      - "geodatosbolivia_planificacion_geobolivia_geonode_acusticowgs84_4b4731cb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_acusticowgs84_4b4731cb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31760
      sha256: "2e7f7eccfdbf6645a6fa71be11a5e6d4954850fcf91a94706bad10c5e61e0351"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_acusticowgs84_4b4731cb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 116540
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_acusticowgs84_4b4731cb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 68315
      sha256: "64b78c4d6c972153cbfecc0787296f52887709c13df7f829358d9352cefc29ab"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acusticowgs84_4b4731cb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acusticowgs84_4b4731cb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acusticowgs84_4b4731cb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.183981, -16.616468, -68.00263, -16.429565]
---

# Contaminación Acústica en el Municipio de La Paz (2013)

Información geoespacial de la identificación de la contaminación acústica en el área urbana del Municipio de La Paz. Elaborado por Oficialía Mayor de Planificación para el Desarrollo (OMPD) del Gobierno Autónomo Municipal de La Paz, en el año 2013.

## Ficha técnica

- **Capa original:** `geonode:acusticowgs84_4b4731cb`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_acusticowgs84_4b4731cb`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_acusticowgs84_4b4731cb)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 39
- **Extensión WGS84:** `[-68.183981, -16.616468, -68.00263, -16.429565]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acusticowgs84_4b4731cb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_acusticowgs84_4b4731cb) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_acusticowgs84_4b4731cb`).
[^metadata]: Metadatos de geonode:acusticowgs84_4b4731cb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acusticowgs84_4b4731cb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_acusticowgs84_4b4731cb/datapackage.json`).
