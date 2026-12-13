---
type: "Dataset"
title: "Área Protegida Monumento Natural Municipal al Accidente Geográfico Natural \"Muela del Diablo\" - GAM Boyuibe"
description: "Información geográfica del Área Protegida Monumento Natural Municipal al Accidente Geográfico Natural \"Muela del Diablo\", creada mediante la Ordenanza Nº 06/2009 de fecha 09 de abril de 2009. Cuyo fin primordial es la protección y conservación de un sitio histórico para el departamento de Santa Cru…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_muela_del_diablo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_muela_del_diablo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_muela_del_diablo/metadata.json"
    title: "Metadatos de geonode:mmaya_muela_del_diablo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_muela_del_diablo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Protegida Monumento Natural Municipal al Accidente Geográfico Natural \"Muela del Diablo\" - GAM Boyuibe"
    alt_label:
      - "geonode:mmaya_muela_del_diablo"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_muela_del_diablo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_muela_del_diablo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9004
      sha256: "45b2a8a3ee39430ece5d612cdf4bc6c349e6b47c0205d660aa6ab37c8a52ec04"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_muela_del_diablo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9316
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_muela_del_diablo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20795
      sha256: "a074835ad88b1353ee8581488e6c7896dd24efb61d5fff3a25e843e8236fe189"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_muela_del_diablo/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_muela_del_diablo/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_muela_del_diablo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.391284, -20.457363, -63.306979, -20.344183]
---

# Área Protegida Monumento Natural Municipal al Accidente Geográfico Natural "Muela del Diablo" - GAM Boyuibe

Información geográfica del Área Protegida Monumento Natural Municipal al Accidente Geográfico Natural "Muela del Diablo", creada mediante la Ordenanza Nº 06/2009 de fecha 09 de abril de 2009. Cuyo fin primordial es la protección y conservación de un sitio histórico para el departamento de Santa Cruz.

## Ficha técnica

- **Capa original:** `geonode:mmaya_muela_del_diablo`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_muela_del_diablo`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_muela_del_diablo)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.391284, -20.457363, -63.306979, -20.344183]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_muela_del_diablo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_muela_del_diablo) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_muela_del_diablo`).
[^metadata]: Metadatos de geonode:mmaya_muela_del_diablo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_muela_del_diablo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_muela_del_diablo/datapackage.json`).
