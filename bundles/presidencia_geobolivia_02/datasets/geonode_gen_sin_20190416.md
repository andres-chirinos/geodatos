---
type: "Dataset"
title: "Centrales Generadoras SIN 16 de Abril 2019, Bolivia"
description: "Centrales Generadoras que inyectan al Sistema Interconectado Nacional SIN para el 16 de Abril de 2019 en Bolivia. Elaborado por el Viceministerio de Electricidad y Energías Alternativas VMEEA. Centrales Hidroeléctricas, Termoeléctricas (Turbo Gas y Diesel Oil), Eólicas, Biomasa y Solar. De acuerdo…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20190416"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20190416)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20190416/metadata.json"
    title: "Metadatos de geonode:gen_sin_20190416 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20190416/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centrales Generadoras SIN 16 de Abril 2019, Bolivia"
    alt_label:
      - "geonode:gen_sin_20190416"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20190416"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20190416/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6699
      sha256: "79aab413c9111b00ed1496f24b10c9cb2b78120b734f91fb9589343756771ee3"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20190416/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15544
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20190416/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25144
      sha256: "697f469d8200ff8d5340d34dfb3129989fd28f050578d83a6db4bdd9e03aaea8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20190416/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20190416/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20190416/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.18338, -21.835192, -63.139838, -13.747522]
---

# Centrales Generadoras SIN 16 de Abril 2019, Bolivia

Centrales Generadoras que inyectan al Sistema Interconectado Nacional SIN para el 16 de Abril de 2019 en Bolivia. Elaborado por el Viceministerio de Electricidad y Energías Alternativas VMEEA. Centrales Hidroeléctricas, Termoeléctricas (Turbo Gas y Diesel Oil), Eólicas, Biomasa y Solar. De acuerdo a reporte y codificación del Comité Nacional de Despacho de Carga CNDC

## Ficha técnica

- **Capa original:** `geonode:gen_sin_20190416`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20190416`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20190416)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 53
- **Extensión WGS84:** `[-68.18338, -21.835192, -63.139838, -13.747522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20190416/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20190416) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gen_sin_20190416`).
[^metadata]: Metadatos de geonode:gen_sin_20190416 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20190416/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gen_sin_20190416/datapackage.json`).
