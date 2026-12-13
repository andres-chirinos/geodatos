---
type: "Dataset"
title: "conirostrumferrugineiventre"
description: "Capa vectorial geonode:conirostrumferrugineiventre de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_conirostrumferrugineiventre"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_conirostrumferrugineiventre)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_conirostrumferrugineiventre/metadata.json"
    title: "Metadatos de geonode:conirostrumferrugineiventre en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_conirostrumferrugineiventre/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "conirostrumferrugineiventre"
    alt_label:
      - "geonode:conirostrumferrugineiventre"
      - "geodatosbolivia_presidencia_geobolivia_geonode_conirostrumferrugineiventre"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_conirostrumferrugineiventre/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 160877
      sha256: "2e93643e1a7f785e45e7716d3fc663655a5208687a6478598ac5f60a5a95c971"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_conirostrumferrugineiventre/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4211040
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_conirostrumferrugineiventre/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 178931
      sha256: "977b39ba2d54655ee47aed6217af810688c18d6fe4e600e93b5db78bb04cf3a8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_conirostrumferrugineiventre/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_conirostrumferrugineiventre/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_conirostrumferrugineiventre/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-77.466661, -17.999998, -63.908327, -7.491664]
---

# conirostrumferrugineiventre

Capa vectorial geonode:conirostrumferrugineiventre de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:conirostrumferrugineiventre`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_conirostrumferrugineiventre`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_conirostrumferrugineiventre)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5952
- **Extensión WGS84:** `[-77.466661, -17.999998, -63.908327, -7.491664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_conirostrumferrugineiventre/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_conirostrumferrugineiventre) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_conirostrumferrugineiventre`).
[^metadata]: Metadatos de geonode:conirostrumferrugineiventre en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_conirostrumferrugineiventre/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_conirostrumferrugineiventre/datapackage.json`).
