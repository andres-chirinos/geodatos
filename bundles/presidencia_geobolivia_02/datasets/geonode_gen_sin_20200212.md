---
type: "Dataset"
title: "Centrales Generadoras SIN 12 de Febrero 2020, Bolivia"
description: "Centrales Generadoras que inyectan al Sistema Interconectado Nacional SIN para el 12 de Febrero de 2020 en Bolivia. Elaborado por el Viceministerio de Electricidad y Energías Alternativas VMEEA. Centrales Hidroeléctricas, Termoeléctricas (Turbo Gas y Diesel Oil), Eólicas, Biomasa y Solar. De acuerd…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20200212"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20200212)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20200212/metadata.json"
    title: "Metadatos de geonode:gen_sin_20200212 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20200212/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centrales Generadoras SIN 12 de Febrero 2020, Bolivia"
    alt_label:
      - "geonode:gen_sin_20200212"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20200212"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20200212/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6827
      sha256: "f22c2eb85b24de895fb42c360bad3fe74a25aa5fa23cbd1c423f48c8c7327fde"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20200212/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15899
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20200212/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25229
      sha256: "582b9154b712e5040916376ea254b9ea9b56325c8c19bf31bf4fed76f995cabe"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20200212/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20200212/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20200212/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.181144, -21.835192, -63.139838, -13.747522]
---

# Centrales Generadoras SIN 12 de Febrero 2020, Bolivia

Centrales Generadoras que inyectan al Sistema Interconectado Nacional SIN para el 12 de Febrero de 2020 en Bolivia. Elaborado por el Viceministerio de Electricidad y Energías Alternativas VMEEA. Centrales Hidroeléctricas, Termoeléctricas (Turbo Gas y Diesel Oil), Eólicas, Biomasa y Solar. De acuerdo a reporte y codificación del Comité Nacional de Despacho de Carga CNDC

## Ficha técnica

- **Capa original:** `geonode:gen_sin_20200212`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20200212`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20200212)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 54
- **Extensión WGS84:** `[-68.181144, -21.835192, -63.139838, -13.747522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20200212/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20200212) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20200212`).
[^metadata]: Metadatos de geonode:gen_sin_20200212 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20200212/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20200212/datapackage.json`).
