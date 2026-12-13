---
type: "Dataset"
title: "Parque Metropolitano de Protección Ecológica del río Piraí - GAM Santa Cruz de la Sierra"
description: "Información geográfica del Parque Metropolitano de Protección Ecológica del río Piraí, creada mediante Ley Autonómica Municipal GAMSCS Nº 1434 de fecha 23 de abril de 2001, por la riqueza de flora y fauna que posee, las funciones ambientales que brinda a la población y por constituirse en Patrimoni…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pirai"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pirai)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pirai/metadata.json"
    title: "Metadatos de geonode:mmaya_pirai en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pirai/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Parque Metropolitano de Protección Ecológica del río Piraí - GAM Santa Cruz de la Sierra"
    alt_label:
      - "geonode:mmaya_pirai"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pirai"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pirai/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9256
      sha256: "c5c5a2f2efae318835092d54874c8ca6c34c9f778251060401816c408d392021"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pirai/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 19803
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pirai/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21667
      sha256: "9da45afe5e40da74662f48fe99a29a32e80d8ba9d0bc5938c5928b2c4d005983"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pirai/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pirai/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pirai/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.258061, -17.819086, -63.186718, -17.658881]
---

# Parque Metropolitano de Protección Ecológica del río Piraí - GAM Santa Cruz de la Sierra

Información geográfica del Parque Metropolitano de Protección Ecológica del río Piraí, creada mediante Ley Autonómica Municipal GAMSCS Nº 1434 de fecha 23 de abril de 2001, por la riqueza de flora y fauna que posee, las funciones ambientales que brinda a la población y por constituirse en Patrimonio Natural y en el Sistema Protector principal de la zona Oeste de la ciudad, respecto a posibles inundaciones, declarándose prioridad municipal su valorización y restauración.

## Ficha técnica

- **Capa original:** `geonode:mmaya_pirai`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pirai`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pirai)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.258061, -17.819086, -63.186718, -17.658881]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pirai/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pirai) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_pirai`).
[^metadata]: Metadatos de geonode:mmaya_pirai en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pirai/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_pirai/datapackage.json`).
