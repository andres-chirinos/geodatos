---
type: "Dataset"
title: "Localización geográfica de juzgados (2016)"
description: "Información geoespacial de la ubicación de Juzgados a nivel nacional, se describe el nombre del recinto, la tipología, el departamento, dirección y teléfono . Elaborado por el Consejo de la Magistratura, con datos actualizados a abril de 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_magistratura_juzgados_032016_93abd5e6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_magistratura_juzgados_032016_93abd5e6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_juzgados_032016_93abd5e6/metadata.json"
    title: "Metadatos de geonode:magistratura_juzgados_032016_93abd5e6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_juzgados_032016_93abd5e6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización geográfica de juzgados (2016)"
    alt_label:
      - "geonode:magistratura_juzgados_032016_93abd5e6"
      - "geodatosbolivia_planificacion_geobolivia_geonode_magistratura_juzgados_032016_93abd5e6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_magistratura_juzgados_032016_93abd5e6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 28634
      sha256: "7bbdd715955267394deaea66aa55dd3b36cb1786745872448b748585a8ffc7fd"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_magistratura_juzgados_032016_93abd5e6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 434426
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_magistratura_juzgados_032016_93abd5e6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29574
      sha256: "e9cecfec8bc7ba6aea4ff0da191bf54063f6920dcb034c4e138c96b72f9d9f75"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_juzgados_032016_93abd5e6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_juzgados_032016_93abd5e6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_juzgados_032016_93abd5e6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.252602, -22.73604, -57.802162, -10.814538]
---

# Localización geográfica de juzgados (2016)

Información geoespacial de la ubicación de Juzgados a nivel nacional, se describe el nombre del recinto, la tipología, el departamento, dirección y teléfono . Elaborado por el Consejo de la Magistratura, con datos actualizados a abril de 2016.

## Ficha técnica

- **Capa original:** `geonode:magistratura_juzgados_032016_93abd5e6`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_magistratura_juzgados_032016_93abd5e6`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_magistratura_juzgados_032016_93abd5e6)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 901
- **Extensión WGS84:** `[-69.252602, -22.73604, -57.802162, -10.814538]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_juzgados_032016_93abd5e6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_magistratura_juzgados_032016_93abd5e6) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_magistratura_juzgados_032016_93abd5e6`).
[^metadata]: Metadatos de geonode:magistratura_juzgados_032016_93abd5e6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_juzgados_032016_93abd5e6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_magistratura_juzgados_032016_93abd5e6/datapackage.json`).
