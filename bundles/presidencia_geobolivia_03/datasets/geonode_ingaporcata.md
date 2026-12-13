---
type: "Dataset"
title: "ingaporcata"
description: "Capa vectorial geonode:ingaporcata de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingaporcata"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ingaporcata)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaporcata/metadata.json"
    title: "Metadatos de geonode:ingaporcata en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaporcata/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ingaporcata"
    alt_label:
      - "geonode:ingaporcata"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ingaporcata"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingaporcata/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 45600
      sha256: "7c16c43a911cdc4e5ccb2d40e2c198cb3a3e866a0c564366029006f4331c037e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingaporcata/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1159808
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingaporcata/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 70533
      sha256: "5f9102fa11dab32db879ad9a5372b0919032dfb1fd0b8b00668c1de708ee0503"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaporcata/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaporcata/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaporcata/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-72.341661, -13.733331, -67.741661, -10.774997]
---

# ingaporcata

Capa vectorial geonode:ingaporcata de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ingaporcata`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ingaporcata`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingaporcata)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1680
- **Extensión WGS84:** `[-72.341661, -13.733331, -67.741661, -10.774997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaporcata/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ingaporcata) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingaporcata`).
[^metadata]: Metadatos de geonode:ingaporcata en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaporcata/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingaporcata/datapackage.json`).
