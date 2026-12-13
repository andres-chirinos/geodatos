---
type: "Dataset"
title: "depto_bien_sentir_cualitativo"
description: "Capa vectorial geonode:depto_bien_sentir_cualitativo de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_depto_bien_sentir_cualitativo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_depto_bien_sentir_cualitativo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_depto_bien_sentir_cualitativo/metadata.json"
    title: "Metadatos de geonode:depto_bien_sentir_cualitativo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_depto_bien_sentir_cualitativo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "depto_bien_sentir_cualitativo"
    alt_label:
      - "geonode:depto_bien_sentir_cualitativo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_depto_bien_sentir_cualitativo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_depto_bien_sentir_cualitativo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1735284
      sha256: "6fa7b122cb0c9bb561b2d561bf22078ecb455e536febc2d2dbc6d8d297b5f53a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_depto_bien_sentir_cualitativo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5076038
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_depto_bien_sentir_cualitativo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_depto_bien_sentir_cualitativo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_depto_bien_sentir_cualitativo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# depto_bien_sentir_cualitativo

Capa vectorial geonode:depto_bien_sentir_cualitativo de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:depto_bien_sentir_cualitativo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_depto_bien_sentir_cualitativo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_depto_bien_sentir_cualitativo)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_depto_bien_sentir_cualitativo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_depto_bien_sentir_cualitativo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_depto_bien_sentir_cualitativo`).
[^metadata]: Metadatos de geonode:depto_bien_sentir_cualitativo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_depto_bien_sentir_cualitativo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_depto_bien_sentir_cualitativo/datapackage.json`).
