---
type: "Dataset"
title: "ilexpseudoebenacea"
description: "Capa vectorial geonode:ilexpseudoebenacea de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ilexpseudoebenacea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ilexpseudoebenacea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexpseudoebenacea/metadata.json"
    title: "Metadatos de geonode:ilexpseudoebenacea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexpseudoebenacea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ilexpseudoebenacea"
    alt_label:
      - "geonode:ilexpseudoebenacea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ilexpseudoebenacea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ilexpseudoebenacea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4457
      sha256: "59138ca251bdf8eb13b2c6a5dc238807c7dc60b588d1051ef7f2f6d87ba420f5"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ilexpseudoebenacea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 47432
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ilexpseudoebenacea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 28973
      sha256: "9d9395dd9423c1e92c0ce57b08146be4dd35907c94a99e7b206b2f7f447dc069"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexpseudoebenacea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexpseudoebenacea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexpseudoebenacea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.933327, -16.599998, -67.424994, -16.183331]
---

# ilexpseudoebenacea

Capa vectorial geonode:ilexpseudoebenacea de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ilexpseudoebenacea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ilexpseudoebenacea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ilexpseudoebenacea)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-67.933327, -16.599998, -67.424994, -16.183331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexpseudoebenacea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ilexpseudoebenacea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ilexpseudoebenacea`).
[^metadata]: Metadatos de geonode:ilexpseudoebenacea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexpseudoebenacea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ilexpseudoebenacea/datapackage.json`).
