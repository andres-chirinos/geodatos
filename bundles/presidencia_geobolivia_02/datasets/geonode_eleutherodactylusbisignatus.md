---
type: "Dataset"
title: "eleutherodactylusbisignatus"
description: "Capa vectorial geonode:eleutherodactylusbisignatus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusbisignatus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusbisignatus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusbisignatus/metadata.json"
    title: "Metadatos de geonode:eleutherodactylusbisignatus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusbisignatus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "eleutherodactylusbisignatus"
    alt_label:
      - "geonode:eleutherodactylusbisignatus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusbisignatus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusbisignatus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4054
      sha256: "9fcb4e9cd438535a152f2579f4f344d9e0f19857b46e84a303fbfa95a3aac9f4"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusbisignatus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28676
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusbisignatus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23777
      sha256: "f1d63813b403d2d255204bd8657890249bc167e34ea5b37edc8759a2731b10f7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusbisignatus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusbisignatus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusbisignatus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.133327, -16.358331, -67.783327, -16.083331]
---

# eleutherodactylusbisignatus

Capa vectorial geonode:eleutherodactylusbisignatus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:eleutherodactylusbisignatus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusbisignatus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusbisignatus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-68.133327, -16.358331, -67.783327, -16.083331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusbisignatus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusbisignatus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_eleutherodactylusbisignatus`).
[^metadata]: Metadatos de geonode:eleutherodactylusbisignatus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusbisignatus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_eleutherodactylusbisignatus/datapackage.json`).
