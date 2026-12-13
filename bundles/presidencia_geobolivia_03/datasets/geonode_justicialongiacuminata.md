---
type: "Dataset"
title: "justicialongiacuminata"
description: "Capa vectorial geonode:justicialongiacuminata de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justicialongiacuminata"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justicialongiacuminata)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justicialongiacuminata/metadata.json"
    title: "Metadatos de geonode:justicialongiacuminata en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justicialongiacuminata/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "justicialongiacuminata"
    alt_label:
      - "geonode:justicialongiacuminata"
      - "geodatosbolivia_presidencia_geobolivia_geonode_justicialongiacuminata"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justicialongiacuminata/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3187
      sha256: "6f8c68e57b84689c5b5f6d38a624c1be02abc20545c67c1d510846dd22071dd9"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justicialongiacuminata/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11440
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_justicialongiacuminata/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20468
      sha256: "9a7f9b711e4b605379187f368aa31dc57fb2e5678f0a3393f119bbbbfec7a421"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justicialongiacuminata/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justicialongiacuminata/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justicialongiacuminata/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.549994, -16.366664, -67.358327, -16.283331]
---

# justicialongiacuminata

Capa vectorial geonode:justicialongiacuminata de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:justicialongiacuminata`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_justicialongiacuminata`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justicialongiacuminata)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-67.549994, -16.366664, -67.358327, -16.283331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justicialongiacuminata/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_justicialongiacuminata) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_justicialongiacuminata`).
[^metadata]: Metadatos de geonode:justicialongiacuminata en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justicialongiacuminata/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_justicialongiacuminata/datapackage.json`).
