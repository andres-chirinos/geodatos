---
type: "Dataset"
title: "Rutas de recoleccion de basura"
description: "Rutas de recolección de basura, fuente SIREMU"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_rutas_recoleccion_basura"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_rutas_recoleccion_basura)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_rutas_recoleccion_basura/metadata.json"
    title: "Metadatos de lapaz:rutas_recoleccion_basura en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_rutas_recoleccion_basura/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rutas de recoleccion de basura"
    alt_label:
      - "lapaz:rutas_recoleccion_basura"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_rutas_recoleccion_basura"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_rutas_recoleccion_basura/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 957266
      sha256: "f26663d6c8070b5b52a01e0698046c6de47254dbe37d384e023e9ae1a2b1d7cf"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_rutas_recoleccion_basura/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2981528
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_rutas_recoleccion_basura/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 295377
      sha256: "81051818fadcc7c6e9388e82305866fc89ef5be1ba1adc3955d33596276e7d50"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_rutas_recoleccion_basura/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_rutas_recoleccion_basura/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_rutas_recoleccion_basura/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170947, -16.570171, -68.039819, -16.429358]
---

# Rutas de recoleccion de basura

Rutas de recolección de basura, fuente SIREMU

## Ficha técnica

- **Capa original:** `lapaz:rutas_recoleccion_basura`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_rutas_recoleccion_basura`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_rutas_recoleccion_basura)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3574
- **Extensión WGS84:** `[-68.170947, -16.570171, -68.039819, -16.429358]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_rutas_recoleccion_basura/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_rutas_recoleccion_basura) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_rutas_recoleccion_basura`).
[^metadata]: Metadatos de lapaz:rutas_recoleccion_basura en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_rutas_recoleccion_basura/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_rutas_recoleccion_basura/datapackage.json`).
