---
type: "Dataset"
title: "Localización de recintos penitenciarios a nivel nacional (2017)"
description: "Localización geográfica de los recintos carcelarios o penitenciarios que se hallan en el territorio nacional, datos actualizados a marzo del 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_penitenciario_52eb76e2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_penitenciario_52eb76e2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_penitenciario_52eb76e2/metadata.json"
    title: "Metadatos de geonode:penitenciario_52eb76e2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_penitenciario_52eb76e2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de recintos penitenciarios a nivel nacional (2017)"
    alt_label:
      - "geonode:penitenciario_52eb76e2"
      - "geodatosbolivia_planificacion_geobolivia_geonode_penitenciario_52eb76e2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_penitenciario_52eb76e2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8835
      sha256: "9a51b4678f06b3a5bd43d79873fc689eb61a7025d17544318e843d41d81e99c9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_penitenciario_52eb76e2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22580
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_penitenciario_52eb76e2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27628
      sha256: "0bf400b7f6e13f0ccdc867993f147ec8fbfa41afa2453c978d8836aae67576ed"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_penitenciario_52eb76e2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_penitenciario_52eb76e2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_penitenciario_52eb76e2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.247706, -22.727859, -57.810574, -10.824075]
---

# Localización de recintos penitenciarios a nivel nacional (2017)

Localización geográfica de los recintos carcelarios o penitenciarios que se hallan en el territorio nacional, datos actualizados a marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:penitenciario_52eb76e2`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_penitenciario_52eb76e2`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_penitenciario_52eb76e2)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 62
- **Extensión WGS84:** `[-69.247706, -22.727859, -57.810574, -10.824075]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_penitenciario_52eb76e2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_penitenciario_52eb76e2) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_penitenciario_52eb76e2`).
[^metadata]: Metadatos de geonode:penitenciario_52eb76e2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_penitenciario_52eb76e2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_penitenciario_52eb76e2/datapackage.json`).
