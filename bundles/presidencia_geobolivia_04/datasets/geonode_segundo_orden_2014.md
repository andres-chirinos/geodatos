---
type: "Dataset"
title: "segundo_orden_2014"
description: "Capa vectorial geonode:segundo_orden_2014 de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_segundo_orden_2014"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_segundo_orden_2014)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_segundo_orden_2014/metadata.json"
    title: "Metadatos de geonode:segundo_orden_2014 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_segundo_orden_2014/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "segundo_orden_2014"
    alt_label:
      - "geonode:segundo_orden_2014"
      - "geodatosbolivia_presidencia_geobolivia_geonode_segundo_orden_2014"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_segundo_orden_2014/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 57954
      sha256: "0b59b184b05e2ae45f4f290bd53a9d2fa7b84da7d908fd6deab973054918d5d7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_segundo_orden_2014/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 241346
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_segundo_orden_2014/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 46490
      sha256: "95182d6d0cc6775fe2b300340369e9b826d54c12d00085276a123c78b73ed494"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_segundo_orden_2014/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_segundo_orden_2014/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_segundo_orden_2014/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.587131, -22.830987, -58.399307, -10.537513]
---

# segundo_orden_2014

Capa vectorial geonode:segundo_orden_2014 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:segundo_orden_2014`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_segundo_orden_2014`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_segundo_orden_2014)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 718
- **Extensión WGS84:** `[-69.587131, -22.830987, -58.399307, -10.537513]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_segundo_orden_2014/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_segundo_orden_2014) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_segundo_orden_2014`).
[^metadata]: Metadatos de geonode:segundo_orden_2014 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_segundo_orden_2014/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_segundo_orden_2014/datapackage.json`).
