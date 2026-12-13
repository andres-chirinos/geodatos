---
type: "Dataset"
title: "focos_0206_2808"
description: "No abstract provided"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_focos_0206_2808"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_focos_0206_2808)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_0206_2808/metadata.json"
    title: "Metadatos de geonode:focos_0206_2808 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_0206_2808/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-08T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "focos_0206_2808"
    alt_label:
      - "geonode:focos_0206_2808"
      - "geodatosbolivia_presidencia_geobolivia_geonode_focos_0206_2808"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_focos_0206_2808/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1452719
      sha256: "ac7eb1f3cc5aa43ac084d208cf70e656fae67c9f45ebbab30906c24626540961"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_focos_0206_2808/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23290323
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_0206_2808/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_0206_2808/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_0206_2808/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.46452, -22.80277, -57.73134, -9.84922]
---

# focos_0206_2808

No abstract provided

## Ficha técnica

- **Capa original:** `geonode:focos_0206_2808`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_focos_0206_2808`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_focos_0206_2808)[^archive]
- **Fecha de archivado:** `2026-11-08`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 56819
- **Extensión WGS84:** `[-69.46452, -22.80277, -57.73134, -9.84922]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_0206_2808/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_focos_0206_2808) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_focos_0206_2808`).
[^metadata]: Metadatos de geonode:focos_0206_2808 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_0206_2808/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_focos_0206_2808/datapackage.json`).
