---
type: "Dataset"
title: "ischnocnemasanctaecrucis"
description: "Capa vectorial geonode:ischnocnemasanctaecrucis de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ischnocnemasanctaecrucis"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ischnocnemasanctaecrucis)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ischnocnemasanctaecrucis/metadata.json"
    title: "Metadatos de geonode:ischnocnemasanctaecrucis en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ischnocnemasanctaecrucis/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ischnocnemasanctaecrucis"
    alt_label:
      - "geonode:ischnocnemasanctaecrucis"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ischnocnemasanctaecrucis"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ischnocnemasanctaecrucis/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 25040
      sha256: "034e462c9f7664cbe38a1b798bd925583ffb548fa78d5360a8873b2bf2ec0f1d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ischnocnemasanctaecrucis/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 678394
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ischnocnemasanctaecrucis/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 49008
      sha256: "f1e209e54b4d4b91b0c501d5a79253a21855ac8a9a2e4431e9818bb9b7d62296"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ischnocnemasanctaecrucis/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ischnocnemasanctaecrucis/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ischnocnemasanctaecrucis/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.874994, -18.133331, -63.449994, -16.874998]
---

# ischnocnemasanctaecrucis

Capa vectorial geonode:ischnocnemasanctaecrucis de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:ischnocnemasanctaecrucis`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ischnocnemasanctaecrucis`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ischnocnemasanctaecrucis)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 592
- **Extensión WGS84:** `[-65.874994, -18.133331, -63.449994, -16.874998]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ischnocnemasanctaecrucis/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ischnocnemasanctaecrucis) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ischnocnemasanctaecrucis`).
[^metadata]: Metadatos de geonode:ischnocnemasanctaecrucis en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ischnocnemasanctaecrucis/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ischnocnemasanctaecrucis/datapackage.json`).
