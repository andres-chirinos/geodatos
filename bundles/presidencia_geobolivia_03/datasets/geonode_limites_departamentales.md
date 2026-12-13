---
type: "Dataset"
title: "Mapa de limites departamentales de Bolivia"
description: "El mapa muestra las divisiones territoriales contempladas como límites departamentales, unidades político-administrativas del territorio boliviano que de acuerdo a la Constitución Política del Estado poseen ineludiblemente, continuidad territorial. Información de carácter referencial generada por e…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limites_departamentales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_limites_departamentales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_departamentales/metadata.json"
    title: "Metadatos de geonode:limites_departamentales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_departamentales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de limites departamentales de Bolivia"
    alt_label:
      - "geonode:limites_departamentales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_limites_departamentales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limites_departamentales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2461352
      sha256: "19b0c1165ad53291c79b92e604e63d416aa5fd891364c6130444afba1196b6cf"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limites_departamentales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5068252
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limites_departamentales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 206719
      sha256: "a33c5ba6cccd90419da989b8af7eb90efd2daa44276d71949677f15199ef3de0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_departamentales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_departamentales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_departamentales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# Mapa de limites departamentales de Bolivia

El mapa muestra las divisiones territoriales contempladas como límites departamentales, unidades político-administrativas del territorio boliviano que de acuerdo a la Constitución Política del Estado poseen ineludiblemente, continuidad territorial.  Información de carácter referencial generada por el Ministerio de Desarrollo Sostenible en el año 2004 y posteriormente publicado por la Unidad Técnica Nacional de Información de la Tierra (SUNIT).

## Ficha técnica

- **Capa original:** `geonode:limites_departamentales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_limites_departamentales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limites_departamentales)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_departamentales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_limites_departamentales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limites_departamentales`).
[^metadata]: Metadatos de geonode:limites_departamentales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_departamentales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_departamentales/datapackage.json`).
