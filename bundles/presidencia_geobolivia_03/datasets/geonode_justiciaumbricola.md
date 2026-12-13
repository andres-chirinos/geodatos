---
type: "Dataset"
title: "justiciaumbricola"
description: "Capa vectorial geonode:justiciaumbricola de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciaumbricola"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciaumbricola)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaumbricola/metadata.json"
    title: "Metadatos de geonode:justiciaumbricola en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaumbricola/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "justiciaumbricola"
    alt_label:
      - "geonode:justiciaumbricola"
      - "geodatosbolivia_presidencia_geobolivia_geonode_justiciaumbricola"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciaumbricola/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8129
      sha256: "eb299972015c5f3453d98c817187e41e2e050ebeedac68fd4434fbb9b1a2f20c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciaumbricola/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 145182
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justiciaumbricola/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 35734
      sha256: "641aa3032678cac8f1a35cac05a17a89a7d5ac273c8772a632be65bc3ae5d4bf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaumbricola/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaumbricola/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaumbricola/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.808328, -15.483331, -68.049994, -14.433331]
---

# justiciaumbricola

Capa vectorial geonode:justiciaumbricola de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:justiciaumbricola`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_justiciaumbricola`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciaumbricola)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 116
- **Extensión WGS84:** `[-68.808328, -15.483331, -68.049994, -14.433331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaumbricola/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justiciaumbricola) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justiciaumbricola`).
[^metadata]: Metadatos de geonode:justiciaumbricola en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaumbricola/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justiciaumbricola/datapackage.json`).
