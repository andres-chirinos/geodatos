---
type: "Dataset"
title: "Cicatrices de quemas del año (2019)"
description: "Información muestra las cicatrices de quemas, elaboradda por la Fundación Amigos de la Naturaleza. (2020). Capas ráster de la detección de área Quemas para Bolivia del producto MCD64A1 a partir de imágenes MODIS [500m] desde 2001 a 2019. Bolivia [Disponible en: http://incendios.fan-bo.org/ Satrifo/…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2019_25d8cae0"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2019_25d8cae0)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2019_25d8cae0/metadata.json"
    title: "Metadatos de geonode:cicatrices_2019_25d8cae0 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2019_25d8cae0/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cicatrices de quemas del año (2019)"
    alt_label:
      - "geonode:cicatrices_2019_25d8cae0"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2019_25d8cae0"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2019_25d8cae0/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 496836
      sha256: "eda63fe2a622ed405b4c5fdea42c57d4a26c0af88d382fe39ad7d13eb1d11343"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2019_25d8cae0/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5211343
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2019_25d8cae0/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 504744
      sha256: "d1932d81eb1e87304447aa94e22564ea5c573fe894818d2800f58a8acc66fb46"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2019_25d8cae0/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2019_25d8cae0/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2019_25d8cae0/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.244141, -22.827637, -57.704102, -9.687988]
---

# Cicatrices de quemas del año (2019)

Información muestra las cicatrices de quemas, elaboradda por la Fundación Amigos de la Naturaleza. (2020). Capas ráster de la detección de área Quemas para Bolivia del producto MCD64A1 a partir de imágenes MODIS [500m] desde 2001 a 2019. Bolivia [Disponible en: http://incendios.fan-bo.org/ Satrifo/mapa-interactivo/ ].

## Ficha técnica

- **Capa original:** `geonode:cicatrices_2019_25d8cae0`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2019_25d8cae0`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2019_25d8cae0)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8947
- **Extensión WGS84:** `[-69.244141, -22.827637, -57.704102, -9.687988]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2019_25d8cae0/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2019_25d8cae0) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cicatrices_2019_25d8cae0`).
[^metadata]: Metadatos de geonode:cicatrices_2019_25d8cae0 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2019_25d8cae0/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cicatrices_2019_25d8cae0/datapackage.json`).
