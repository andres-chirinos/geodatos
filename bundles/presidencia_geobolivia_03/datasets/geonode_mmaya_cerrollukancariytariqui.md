---
type: "Dataset"
title: "Cerros Llucancari y Taraqui - GAM La Paz"
description: "Información geográfica de los Cerros Llucancari y Taraqui, creado a través de la Ordenanza Municipal Nº 147/2000 HAM - HCM 117/2000, declarado como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerrollukancariytariqui"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerrollukancariytariqui)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerrollukancariytariqui/metadata.json"
    title: "Metadatos de geonode:mmaya_cerrollukancariytariqui en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerrollukancariytariqui/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cerros Llucancari y Taraqui - GAM La Paz"
    alt_label:
      - "geonode:mmaya_cerrollukancariytariqui"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerrollukancariytariqui"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerrollukancariytariqui/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5315
      sha256: "aabc28db9c5c6215c33ae45f5e42653287a4910bf0559b22c50501d389e3032f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerrollukancariytariqui/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1582
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerrollukancariytariqui/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17026
      sha256: "42247fd7ea936e7dd4084e49e2ce6be0cd82467c95d4ba974139c78062872ca4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerrollukancariytariqui/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerrollukancariytariqui/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerrollukancariytariqui/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.104142, -16.590298, -68.089545, -16.577601]
---

# Cerros Llucancari y Taraqui - GAM La Paz

Información geográfica de los Cerros Llucancari y Taraqui, creado a través de la Ordenanza Municipal Nº 147/2000 HAM - HCM 117/2000, declarado como patrimonio natural paisajístico del Municipio de La Paz para su conservación y protección.

## Ficha técnica

- **Capa original:** `geonode:mmaya_cerrollukancariytariqui`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerrollukancariytariqui`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerrollukancariytariqui)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.104142, -16.590298, -68.089545, -16.577601]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerrollukancariytariqui/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerrollukancariytariqui) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_cerrollukancariytariqui`).
[^metadata]: Metadatos de geonode:mmaya_cerrollukancariytariqui en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerrollukancariytariqui/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_cerrollukancariytariqui/datapackage.json`).
