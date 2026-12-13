---
type: "Dataset"
title: "casoslapaz"
description: "Capa vectorial sit:casoslapaz de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_casoslapaz"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_casoslapaz)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_casoslapaz/metadata.json"
    title: "Metadatos de sit:casoslapaz en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_casoslapaz/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "casoslapaz"
    alt_label:
      - "sit:casoslapaz"
      - "geodatosbolivia_lapaz_sit_alt_sit_casoslapaz"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_casoslapaz/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7779904
      sha256: "c8e63e676c6960f0a72799dc7f8bb69bf5d59a9b8484d36d43f46897b1568e77"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_casoslapaz/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 72815247
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_casoslapaz/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 773337
      sha256: "a95097e6baf8c576f1f60bb2a756d1c64deca559b7b7f36236a640c72371720c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_casoslapaz/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_casoslapaz/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_casoslapaz/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170837, -16.612298, -67.664606, -15.697605]
---

# casoslapaz

Capa vectorial sit:casoslapaz de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:casoslapaz`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_casoslapaz`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_casoslapaz)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 100000
- **Extensión WGS84:** `[-68.170837, -16.612298, -67.664606, -15.697605]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_casoslapaz/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_casoslapaz) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_casoslapaz`).
[^metadata]: Metadatos de sit:casoslapaz en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_casoslapaz/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_casoslapaz/datapackage.json`).
