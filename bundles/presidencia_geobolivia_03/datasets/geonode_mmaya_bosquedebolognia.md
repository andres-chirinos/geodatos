---
type: "Dataset"
title: "Área Protegida Municipal Bosque de Bolognia - GAM La Paz"
description: "Información Geográfica del Área Protegida Municipal Bosque de Bolognia, con base legal: Resolución Municipal Nº 112/1996. Área que por sus características naturales (bio-físicas) cumplen principalmente funciones de protección del entorno natural dada sus características geológicas, edáficas o de co…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquedebolognia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquedebolognia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bosquedebolognia/metadata.json"
    title: "Metadatos de geonode:mmaya_bosquedebolognia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bosquedebolognia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida Municipal Bosque de Bolognia - GAM La Paz"
    alt_label:
      - "geonode:mmaya_bosquedebolognia"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquedebolognia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquedebolognia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7105
      sha256: "39e969632264a9332bb65d3112d05006d1ac6d756be5c5c5261eb8e642eed0b2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquedebolognia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5453
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquedebolognia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18167
      sha256: "ebbe1519c783f52fb8d2f2d60dd819e26d9ea455da4b28a4f2b5962c3d10081d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bosquedebolognia/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bosquedebolognia/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bosquedebolognia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.110881, -16.527572, -68.088043, -16.506607]
---

# Área Protegida Municipal Bosque de Bolognia - GAM La Paz

Información Geográfica del Área Protegida Municipal Bosque de Bolognia, con base legal: Resolución Municipal Nº 112/1996. Área que por sus características naturales (bio-físicas) cumplen principalmente funciones de protección del entorno natural dada sus características geológicas, edáficas o de configuración espacial a nivel de cuenca o microcuenca, además de contener valores naturales relevantes.

## Ficha técnica

- **Capa original:** `geonode:mmaya_bosquedebolognia`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquedebolognia`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquedebolognia)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.110881, -16.527572, -68.088043, -16.506607]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bosquedebolognia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquedebolognia) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_bosquedebolognia`).
[^metadata]: Metadatos de geonode:mmaya_bosquedebolognia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bosquedebolognia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_bosquedebolognia/datapackage.json`).
