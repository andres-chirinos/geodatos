---
type: "Dataset"
title: "Mapa de Limites Provinciales de Bolivia"
description: "El mapa nos muestra información sobre los limites provinciales de cada departamento de Bolivia, elaborado por el SUNIT,"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limites_provinciales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_limites_provinciales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_provinciales/metadata.json"
    title: "Metadatos de geonode:limites_provinciales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_provinciales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Limites Provinciales de Bolivia"
    alt_label:
      - "geonode:limites_provinciales"
      - "geodatosbolivia_presidencia_geobolivia_geonode_limites_provinciales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limites_provinciales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6889701
      sha256: "27e5ebfd6519fec682c57fef4cd3b2b704be7475dcce00326aaf85b3d85006cf"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limites_provinciales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16618424
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limites_provinciales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 899317
      sha256: "d4922b77eccd609344d54d48996de7d48c4aaa40a5f727164e3a4ef5c183fe2c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_provinciales/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_provinciales/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_provinciales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# Mapa de Limites Provinciales de Bolivia

El mapa nos muestra información sobre los limites provinciales de cada departamento de Bolivia, elaborado por el SUNIT,

## Ficha técnica

- **Capa original:** `geonode:limites_provinciales`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_limites_provinciales`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limites_provinciales)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 112
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_provinciales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_limites_provinciales) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limites_provinciales`).
[^metadata]: Metadatos de geonode:limites_provinciales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_provinciales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_provinciales/datapackage.json`).
