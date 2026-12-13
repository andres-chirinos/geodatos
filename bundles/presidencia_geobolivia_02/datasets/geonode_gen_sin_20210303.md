---
type: "Dataset"
title: "Centrales Generadoras SIN 3 de Marzo de 2021, Bolivia"
description: "Centrales Generadoras que inyectan al Sistema Interconectado Nacional SIN para el 3 de Marzo de 2021 en Bolivia. Elaborado por el Viceministerio de Electricidad y Energías Alternativas VMEEA. Centrales Hidroeléctricas, Termoeléctricas (Turbo Gas y Diesel Oil), Eólicas, Biomasa y Solar. De acuerdo a…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20210303"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20210303)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20210303/metadata.json"
    title: "Metadatos de geonode:gen_sin_20210303 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20210303/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centrales Generadoras SIN 3 de Marzo de 2021, Bolivia"
    alt_label:
      - "geonode:gen_sin_20210303"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20210303"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20210303/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6694
      sha256: "109e59ee053e5c889e89e41b5ac311a449ada305e9e6e61c0d4ee68aadd4d36f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20210303/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15608
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20210303/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25024
      sha256: "c5a936caa812dcc499c29a2936d02c815dbe6bf0c69928ab226dface9f64be62"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20210303/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20210303/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20210303/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.181144, -21.835192, -63.139838, -13.747522]
---

# Centrales Generadoras SIN 3 de Marzo de 2021, Bolivia

Centrales Generadoras que inyectan al Sistema Interconectado Nacional SIN para el 3 de Marzo de 2021 en Bolivia. Elaborado por el Viceministerio de Electricidad y Energías Alternativas VMEEA. Centrales Hidroeléctricas, Termoeléctricas (Turbo Gas y Diesel Oil), Eólicas, Biomasa y Solar. De acuerdo a reporte y codificación del Comité Nacional de Despacho de Carga CNDC

## Ficha técnica

- **Capa original:** `geonode:gen_sin_20210303`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20210303`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20210303)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 53
- **Extensión WGS84:** `[-68.181144, -21.835192, -63.139838, -13.747522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20210303/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20210303) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20210303`).
[^metadata]: Metadatos de geonode:gen_sin_20210303 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20210303/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20210303/datapackage.json`).
