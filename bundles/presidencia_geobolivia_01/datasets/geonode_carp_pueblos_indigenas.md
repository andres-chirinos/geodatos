---
type: "Dataset"
title: "carp_pueblos_indigenas"
description: "No abstract provided"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carp_pueblos_indigenas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_carp_pueblos_indigenas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_pueblos_indigenas/metadata.json"
    title: "Metadatos de geonode:carp_pueblos_indigenas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_pueblos_indigenas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "carp_pueblos_indigenas"
    alt_label:
      - "geonode:carp_pueblos_indigenas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_carp_pueblos_indigenas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carp_pueblos_indigenas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 96144
      sha256: "5f545e05f90b1a5555316d38f97ac6b841aa99efdbf225bf9853b807fd7dfbd2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_carp_pueblos_indigenas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 230306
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_pueblos_indigenas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_pueblos_indigenas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_pueblos_indigenas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.731168, -21.933941, -58.265292, -14.411393]
---

# carp_pueblos_indigenas

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:carp_pueblos_indigenas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_carp_pueblos_indigenas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carp_pueblos_indigenas)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-63.731168, -21.933941, -58.265292, -14.411393]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_pueblos_indigenas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_carp_pueblos_indigenas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_carp_pueblos_indigenas`).
[^metadata]: Metadatos de geonode:carp_pueblos_indigenas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_pueblos_indigenas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_carp_pueblos_indigenas/datapackage.json`).
