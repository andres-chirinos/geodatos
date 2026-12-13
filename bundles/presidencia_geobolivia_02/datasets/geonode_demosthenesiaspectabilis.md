---
type: "Dataset"
title: "demosthenesiaspectabilis"
description: "Capa vectorial geonode:demosthenesiaspectabilis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiaspectabilis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiaspectabilis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiaspectabilis/metadata.json"
    title: "Metadatos de geonode:demosthenesiaspectabilis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiaspectabilis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "demosthenesiaspectabilis"
    alt_label:
      - "geonode:demosthenesiaspectabilis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiaspectabilis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiaspectabilis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 120488
      sha256: "5bd07adf6602a4990460244eff12da043f0092945f088a7893b05990342af48b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiaspectabilis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3403104
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiaspectabilis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 177208
      sha256: "d52cb93eab8841103e945b98c42d933b2af52e0ef96319b1defb05da0ae0e723"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiaspectabilis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiaspectabilis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiaspectabilis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-75.966661, -16.633331, -67.466661, -9.608331]
---

# demosthenesiaspectabilis

Capa vectorial geonode:demosthenesiaspectabilis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:demosthenesiaspectabilis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiaspectabilis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiaspectabilis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6464
- **Extensión WGS84:** `[-75.966661, -16.633331, -67.466661, -9.608331]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiaspectabilis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiaspectabilis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_demosthenesiaspectabilis`).
[^metadata]: Metadatos de geonode:demosthenesiaspectabilis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiaspectabilis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_demosthenesiaspectabilis/datapackage.json`).
