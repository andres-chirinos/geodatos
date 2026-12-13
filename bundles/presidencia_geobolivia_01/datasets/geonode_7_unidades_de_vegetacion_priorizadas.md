---
type: "Dataset"
title: "Unidades de Vegetación Priorizadas"
description: "Información geográfica que muestra los diferentes tipos de vegetación que fueron priorizados en discusión con especialistas: bosques de queñua, pradera altiplánica, praderas nativas altoandinas, bofedales, tolares, bosques de montaña secos interandinos, praderas y tundras montañosas, sabanas inunda…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_7_unidades_de_vegetacion_priorizadas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_7_unidades_de_vegetacion_priorizadas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_7_unidades_de_vegetacion_priorizadas/metadata.json"
    title: "Metadatos de geonode:7_unidades_de_vegetacion_priorizadas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_7_unidades_de_vegetacion_priorizadas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades de Vegetación Priorizadas"
    alt_label:
      - "geonode:7_unidades_de_vegetacion_priorizadas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_7_unidades_de_vegetacion_priorizadas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_7_unidades_de_vegetacion_priorizadas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3948034
      sha256: "ccceee49868fbf9491c2c898c95ea9548ca7f0d7c6b6d98b47d0f4cec12a6e4f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_7_unidades_de_vegetacion_priorizadas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8244813
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_7_unidades_de_vegetacion_priorizadas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1020347
      sha256: "623bfbe4d490f072a0c6fcd4486ffca7767b74e97826bdb844425df29a680f01"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_7_unidades_de_vegetacion_priorizadas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_7_unidades_de_vegetacion_priorizadas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_7_unidades_de_vegetacion_priorizadas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644293, -22.90008, -58.857753, -11.041237]
---

# Unidades de Vegetación Priorizadas

Información geográfica que muestra los diferentes tipos de vegetación que fueron priorizados en discusión con especialistas: bosques de queñua, pradera altiplánica, praderas nativas altoandinas, bofedales, tolares, bosques de montaña secos interandinos, praderas y tundras montañosas, sabanas inundables.

## Ficha técnica

- **Capa original:** `geonode:7_unidades_de_vegetacion_priorizadas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_7_unidades_de_vegetacion_priorizadas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_7_unidades_de_vegetacion_priorizadas)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-69.644293, -22.90008, -58.857753, -11.041237]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_7_unidades_de_vegetacion_priorizadas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_7_unidades_de_vegetacion_priorizadas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_7_unidades_de_vegetacion_priorizadas`).
[^metadata]: Metadatos de geonode:7_unidades_de_vegetacion_priorizadas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_7_unidades_de_vegetacion_priorizadas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_7_unidades_de_vegetacion_priorizadas/datapackage.json`).
