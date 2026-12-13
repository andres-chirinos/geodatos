---
type: "Dataset"
title: "Oecomysphaeotis"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oecomysphaeotis_5a8b4934"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oecomysphaeotis_5a8b4934)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oecomysphaeotis_5a8b4934/metadata.json"
    title: "Metadatos de geonode:oecomysphaeotis_5a8b4934 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oecomysphaeotis_5a8b4934/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Oecomysphaeotis"
    alt_label:
      - "geonode:oecomysphaeotis_5a8b4934"
      - "geodatosbolivia_planificacion_geobolivia_geonode_oecomysphaeotis_5a8b4934"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oecomysphaeotis_5a8b4934/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 455079
      sha256: "b26c4c95679e210f0eb0d26a42e5eb93a57f8604fc172b6a7c61f88e3e6bc026"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oecomysphaeotis_5a8b4934/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12865949
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_oecomysphaeotis_5a8b4934/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 747159
      sha256: "ac07b89a8f1e5d06efa1b246cf19d6c9f1e3302b1d4a7eeb3329783f3462a4ed"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oecomysphaeotis_5a8b4934/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oecomysphaeotis_5a8b4934/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oecomysphaeotis_5a8b4934/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-76.774995, -19.816665, -63.241661, -6.491664]
---

# Oecomysphaeotis

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:oecomysphaeotis_5a8b4934`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_oecomysphaeotis_5a8b4934`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oecomysphaeotis_5a8b4934)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13452
- **Extensión WGS84:** `[-76.774995, -19.816665, -63.241661, -6.491664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oecomysphaeotis_5a8b4934/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_oecomysphaeotis_5a8b4934) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_oecomysphaeotis_5a8b4934`).
[^metadata]: Metadatos de geonode:oecomysphaeotis_5a8b4934 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oecomysphaeotis_5a8b4934/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_oecomysphaeotis_5a8b4934/datapackage.json`).
