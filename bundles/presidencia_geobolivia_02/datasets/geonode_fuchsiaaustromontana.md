---
type: "Dataset"
title: "fuchsiaaustromontana"
description: "Capa vectorial geonode:fuchsiaaustromontana de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaaustromontana"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaaustromontana)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiaaustromontana/metadata.json"
    title: "Metadatos de geonode:fuchsiaaustromontana en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiaaustromontana/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "fuchsiaaustromontana"
    alt_label:
      - "geonode:fuchsiaaustromontana"
      - "geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaaustromontana"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaaustromontana/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25291
      sha256: "f208a2b88fdeadb16dbd7adaad77b52471eb8e98f89c0950a9e468c2c04f4dc4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaaustromontana/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 638682
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaaustromontana/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46374
      sha256: "ad975eabff5759ad72cf72ec09b748461240935c33cd06c5e508a11db04055a3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiaaustromontana/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiaaustromontana/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiaaustromontana/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-73.491661, -15.474998, -68.491661, -12.616664]
---

# fuchsiaaustromontana

Capa vectorial geonode:fuchsiaaustromontana de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:fuchsiaaustromontana`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaaustromontana`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaaustromontana)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 488
- **Extensión WGS84:** `[-73.491661, -15.474998, -68.491661, -12.616664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiaaustromontana/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaaustromontana) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fuchsiaaustromontana`).
[^metadata]: Metadatos de geonode:fuchsiaaustromontana en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiaaustromontana/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fuchsiaaustromontana/datapackage.json`).
