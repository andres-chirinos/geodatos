---
type: "Dataset"
title: "pob_caprinos"
description: "Capa vectorial geonode:pob_caprinos de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pob_caprinos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pob_caprinos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_caprinos/metadata.json"
    title: "Metadatos de geonode:pob_caprinos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_caprinos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "pob_caprinos"
    alt_label:
      - "geonode:pob_caprinos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pob_caprinos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pob_caprinos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5103643
      sha256: "d20718453dfb107a73925e7e5eca1cfcfec3a4120b08944c4f973a6c99d65b84"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pob_caprinos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15825057
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pob_caprinos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 896537
      sha256: "52bd1e0d645edf6401c0db63422baff1dd5ca7bacd3b04ff6356983a4c9233b6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_caprinos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_caprinos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_caprinos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.574867, -22.906565, -57.636926, -9.669644]
---

# pob_caprinos

Capa vectorial geonode:pob_caprinos de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:pob_caprinos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pob_caprinos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pob_caprinos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 194
- **Extensión WGS84:** `[-69.574867, -22.906565, -57.636926, -9.669644]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_caprinos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pob_caprinos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pob_caprinos`).
[^metadata]: Metadatos de geonode:pob_caprinos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_caprinos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pob_caprinos/datapackage.json`).
