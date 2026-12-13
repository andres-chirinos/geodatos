---
type: "Dataset"
title: "Categoria de accesibilidad de comunidades a centros poblados_ 2013"
description: "Tiempo de viaje desde las comunidades hacia centros poblados, y categorías de accesibilidad. Datos derivados del modelo de accesibilidad de Boillat et al. (2013)."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cat_access"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cat_access)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cat_access/metadata.json"
    title: "Metadatos de geonode:cat_access en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cat_access/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Categoria de accesibilidad de comunidades a centros poblados_ 2013"
    alt_label:
      - "geonode:cat_access"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cat_access"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cat_access/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9299284
      sha256: "bb82567087924971a62182c3c1c3f712f84a78e7c5733642aed8327fa98e7aba"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cat_access/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31812337
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cat_access/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 6862631
      sha256: "ea60930b4fba44ab7a489ca56fe3991917530f2e56971bd4643f1258c6aef0d0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cat_access/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cat_access/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cat_access/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642911, -22.903357, -57.454844, -9.669519]
---

# Categoria de accesibilidad de comunidades a centros poblados_ 2013

Tiempo de viaje desde las comunidades hacia centros poblados, y categorías de accesibilidad. Datos derivados del modelo de accesibilidad de Boillat et al. (2013).

## Ficha técnica

- **Capa original:** `geonode:cat_access`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cat_access`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cat_access)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14459
- **Extensión WGS84:** `[-69.642911, -22.903357, -57.454844, -9.669519]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cat_access/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cat_access) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cat_access`).
[^metadata]: Metadatos de geonode:cat_access en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cat_access/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cat_access/datapackage.json`).
