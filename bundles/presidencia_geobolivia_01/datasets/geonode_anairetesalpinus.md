---
type: "Dataset"
title: "anairetesalpinus"
description: "Capa vectorial geonode:anairetesalpinus de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_anairetesalpinus"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_anairetesalpinus)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_anairetesalpinus/metadata.json"
    title: "Metadatos de geonode:anairetesalpinus en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_anairetesalpinus/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "anairetesalpinus"
    alt_label:
      - "geonode:anairetesalpinus"
      - "geodatosbolivia_presidencia_geobolivia_geonode_anairetesalpinus"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_anairetesalpinus/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 61951
      sha256: "96d344937bf50899cb92148d309ec127c4d42c0a32c3ce985832b0781b5e8f92"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_anairetesalpinus/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1487696
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_anairetesalpinus/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 75502
      sha256: "9b0bb5934ebf84b00b616c5f4f4431543de6e7cb3e861239800cbc326f410068"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_anairetesalpinus/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_anairetesalpinus/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_anairetesalpinus/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-78.208328, -16.674998, -67.674994, -7.908331]
---

# anairetesalpinus

Capa vectorial geonode:anairetesalpinus de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:anairetesalpinus`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_anairetesalpinus`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_anairetesalpinus)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1440
- **Extensión WGS84:** `[-78.208328, -16.674998, -67.674994, -7.908331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_anairetesalpinus/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_anairetesalpinus) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_anairetesalpinus`).
[^metadata]: Metadatos de geonode:anairetesalpinus en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_anairetesalpinus/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_anairetesalpinus/datapackage.json`).
