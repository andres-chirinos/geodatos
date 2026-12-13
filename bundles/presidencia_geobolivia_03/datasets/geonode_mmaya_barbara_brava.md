---
type: "Dataset"
title: "Área Protegida Municipal Las Lagunas Santa Barbara y Laguna Brava - GAM San Carlos"
description: "Información geográfica Área Protegida Municipal Las Lagunas Santa Barbara y Laguna Brava, creada mediante la Ordenanza Municipal Nº 0013/2002 de fecha 12 de agosto de 2002. En el territorio se encuentra el cuerpo de agua y sus áreas de influencia es decir todos los humedales más la zona de serranía…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_barbara_brava"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_barbara_brava)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_barbara_brava/metadata.json"
    title: "Metadatos de geonode:mmaya_barbara_brava en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_barbara_brava/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida Municipal Las Lagunas Santa Barbara y Laguna Brava - GAM San Carlos"
    alt_label:
      - "geonode:mmaya_barbara_brava"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_barbara_brava"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_barbara_brava/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3323
      sha256: "0f86a556ff9f05712330f9342568d4009edfff1d52cb9dad2bdcd79bfab11bc7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_barbara_brava/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3151
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_barbara_brava/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18631
      sha256: "08842556e4f84decf1bdccd47fb05ee54d3322a7074745e2304b04b8e27630f9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_barbara_brava/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_barbara_brava/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_barbara_brava/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.786318, -17.038597, -63.720374, -16.990628]
---

# Área Protegida Municipal Las Lagunas Santa Barbara y Laguna Brava - GAM San Carlos

Información geográfica Área Protegida Municipal Las Lagunas Santa Barbara y Laguna Brava, creada mediante la Ordenanza Municipal Nº 0013/2002 de fecha 12 de agosto de 2002. En el territorio se encuentra el cuerpo de agua y sus áreas de influencia es decir todos los humedales más la zona de serranías de Concepción y San Esteban.

## Ficha técnica

- **Capa original:** `geonode:mmaya_barbara_brava`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_barbara_brava`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_barbara_brava)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.786318, -17.038597, -63.720374, -16.990628]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_barbara_brava/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_barbara_brava) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_barbara_brava`).
[^metadata]: Metadatos de geonode:mmaya_barbara_brava en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_barbara_brava/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_barbara_brava/datapackage.json`).
