---
type: "Dataset"
title: "Restriccion Patron Especial Mirador"
description: "Capa vectorial sit:lusu_restriccionpem de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_restriccionpem"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_lusu_restriccionpem)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_restriccionpem/metadata.json"
    title: "Metadatos de sit:lusu_restriccionpem en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_restriccionpem/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Restriccion Patron Especial Mirador"
    alt_label:
      - "sit:lusu_restriccionpem"
      - "geodatosbolivia_lapaz_sit_alt_sit_lusu_restriccionpem"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_restriccionpem/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15061
      sha256: "00a3bb0d85acc622b508501f98140fbf6e075781a2b173cd8e2e7a7db72c2fab"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_restriccionpem/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43206
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_lusu_restriccionpem/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24004
      sha256: "2259dd3bfb292778dbd0d83836635a8bf6e719f3c89167ec1fc2ac34a998753a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_restriccionpem/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_restriccionpem/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_restriccionpem/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170828, -16.565663, -68.070493, -16.481032]
---

# Restriccion Patron Especial Mirador

Capa vectorial sit:lusu_restriccionpem de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:lusu_restriccionpem`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_lusu_restriccionpem`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_restriccionpem)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 27
- **Extensión WGS84:** `[-68.170828, -16.565663, -68.070493, -16.481032]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_restriccionpem/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_lusu_restriccionpem) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_lusu_restriccionpem`).
[^metadata]: Metadatos de sit:lusu_restriccionpem en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_restriccionpem/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_lusu_restriccionpem/datapackage.json`).
