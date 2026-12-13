---
type: "Dataset"
title: "phrynopuskempffi"
description: "Capa vectorial geonode:phrynopuskempffi de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phrynopuskempffi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_phrynopuskempffi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuskempffi/metadata.json"
    title: "Metadatos de geonode:phrynopuskempffi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuskempffi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "phrynopuskempffi"
    alt_label:
      - "geonode:phrynopuskempffi"
      - "geodatosbolivia_presidencia_geobolivia_geonode_phrynopuskempffi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phrynopuskempffi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3248
      sha256: "c3f3fa6035e7266127497b56d696789d10912935cf0da7646f3fded53f6fbefe"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phrynopuskempffi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17900
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_phrynopuskempffi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24223
      sha256: "28be46919c400e81ef6e04532ef8f91bc25431492cf6dc1066bbcc2f20572bce"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuskempffi/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuskempffi/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuskempffi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.791661, -17.849998, -64.591661, -17.658331]
---

# phrynopuskempffi

Capa vectorial geonode:phrynopuskempffi de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:phrynopuskempffi`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_phrynopuskempffi`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phrynopuskempffi)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-64.791661, -17.849998, -64.591661, -17.658331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuskempffi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_phrynopuskempffi) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_phrynopuskempffi`).
[^metadata]: Metadatos de geonode:phrynopuskempffi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuskempffi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_phrynopuskempffi/datapackage.json`).
