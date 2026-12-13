---
type: "Dataset"
title: "agu_zon_hid"
description: "Capa vectorial geonode:agu_zon_hid de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_agu_zon_hid"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_agu_zon_hid)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_zon_hid/metadata.json"
    title: "Metadatos de geonode:agu_zon_hid en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_zon_hid/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "agu_zon_hid"
    alt_label:
      - "geonode:agu_zon_hid"
      - "geodatosbolivia_presidencia_geobolivia_geonode_agu_zon_hid"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_agu_zon_hid/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9208705
      sha256: "d9f3256df6f5d6125a0f18caf455004bd14f664cf76db946ecc0d5f41d1b41a0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_agu_zon_hid/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23306306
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_zon_hid/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_zon_hid/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_zon_hid/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.118759, -20.231673, -66.344683, -14.057225]
---

# agu_zon_hid

Capa vectorial geonode:agu_zon_hid de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:agu_zon_hid`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_agu_zon_hid`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_agu_zon_hid)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-71.118759, -20.231673, -66.344683, -14.057225]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_zon_hid/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_agu_zon_hid) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_agu_zon_hid`).
[^metadata]: Metadatos de geonode:agu_zon_hid en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_zon_hid/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_agu_zon_hid/datapackage.json`).
