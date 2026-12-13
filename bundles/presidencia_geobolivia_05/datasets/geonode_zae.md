---
type: "Dataset"
title: "Mapa de zonificación agroecológica del departamento de Chuquisaca_ 2000"
description: "El presente mapa representa una síntesis de los estudios efectuados sobre los recursos naturales renovables del departamento de Chuquisaca y su uso, en particular, sobre sus características biofísicas y socioeconómicas. Elaborado por el Proyecto de Zonificación Agroecológica y Establecimiento de un…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zae"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zae)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zae/metadata.json"
    title: "Metadatos de geonode:zae en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zae/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de zonificación agroecológica del departamento de Chuquisaca_ 2000"
    alt_label:
      - "geonode:zae"
      - "geodatosbolivia_presidencia_geobolivia_geonode_zae"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zae/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 375399
      sha256: "7f34cb6dea7d1585ee6ea8a1bb6890d08c59eaa6db24263f9b3b91f6d3eb685d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zae/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1177286
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zae/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 260377
      sha256: "fae14b6f6ad0dbcb644a9c1e64a6612d88fc84bb4208f2d9118542f7777c189c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zae/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zae/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zae/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.693227, -21.511627, -62.196032, -18.343916]
---

# Mapa de zonificación agroecológica del departamento de Chuquisaca_ 2000

El presente mapa representa una síntesis de los estudios efectuados sobre los recursos naturales renovables del departamento de Chuquisaca y su uso, en particular, sobre sus características biofísicas y socioeconómicas. Elaborado por el Proyecto de Zonificación Agroecológica y Establecimiento de una Base de Datos y Red de Sistema de Información Geográfica en Bolivia (ZONISIG) de la Unidad de Ordenamiento Territorial, en el año 2000 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:zae`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_zae`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zae)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 188
- **Extensión WGS84:** `[-65.693227, -21.511627, -62.196032, -18.343916]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zae/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zae) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zae`).
[^metadata]: Metadatos de geonode:zae en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zae/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zae/datapackage.json`).
