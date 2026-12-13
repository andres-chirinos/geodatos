---
type: "Dataset"
title: "Cicatrices de Incendio Bolivia 2020_ ABT"
description: "Se muestra las coberturas de las cicatrices de incendios originados en el territorio nacional en la gestión 2020 de marzo hasta comienzos de octubre, localizándose en los municipios y áreas protegidas nacionales, dato de la Autoridad y Fiscalización y Control Social de Bosques y Tierra (ABT). Infor…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cicatriz_incendio_abt2020"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cicatriz_incendio_abt2020)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cicatriz_incendio_abt2020/metadata.json"
    title: "Metadatos de geonode:cicatriz_incendio_abt2020 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cicatriz_incendio_abt2020/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cicatrices de Incendio Bolivia 2020_ ABT"
    alt_label:
      - "geonode:cicatriz_incendio_abt2020"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cicatriz_incendio_abt2020"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cicatriz_incendio_abt2020/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 43063366
      sha256: "eac5634bdf23cd9e12300ff434bb4f93824ea769c2fe96349c8e4c823125a47a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cicatriz_incendio_abt2020/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 90226791
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cicatriz_incendio_abt2020/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3975936
      sha256: "55536e17b3ff4828914bc394b85cc7b0b0c84e7cf2b1fcdcc7d14421a4703f41"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cicatriz_incendio_abt2020/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cicatriz_incendio_abt2020/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cicatriz_incendio_abt2020/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.004641, -21.923981, -57.701481, -11.681398]
---

# Cicatrices de Incendio Bolivia 2020_ ABT

Se muestra las coberturas de las cicatrices de incendios originados en el territorio nacional en la gestión 2020 de marzo hasta comienzos de octubre, localizándose en los municipios y áreas protegidas nacionales, dato de la Autoridad y Fiscalización y Control Social de Bosques y Tierra (ABT). Información obtenida del Viceministerio de Defensa Civil a fecha 7 octubre del 2020.

## Ficha técnica

- **Capa original:** `geonode:cicatriz_incendio_abt2020`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cicatriz_incendio_abt2020`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cicatriz_incendio_abt2020)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 264
- **Extensión WGS84:** `[-69.004641, -21.923981, -57.701481, -11.681398]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cicatriz_incendio_abt2020/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cicatriz_incendio_abt2020) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cicatriz_incendio_abt2020`).
[^metadata]: Metadatos de geonode:cicatriz_incendio_abt2020 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cicatriz_incendio_abt2020/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cicatriz_incendio_abt2020/datapackage.json`).
