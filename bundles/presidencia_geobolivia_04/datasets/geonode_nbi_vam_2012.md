---
type: "Dataset"
title: "Indicadores Sociales (VAM-NBI)_ 2012"
description: "El mapa muestra los indicadores sociales de Pobreza, Necesidades Básicas Insatisfechas y Vulnerabilidad a la Seguridad Alimentaria a nivel municipal. Elaborado en base a datos del Censo 2012 por GeoBolivia con datos proporcionados por la Unidad de Análisis de Políticas Sociales y Económicas (UDAPE)…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nbi_vam_2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_nbi_vam_2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nbi_vam_2012/metadata.json"
    title: "Metadatos de geonode:nbi_vam_2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nbi_vam_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Indicadores Sociales (VAM-NBI)_ 2012"
    alt_label:
      - "geonode:nbi_vam_2012"
      - "geodatosbolivia_presidencia_geobolivia_geonode_nbi_vam_2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nbi_vam_2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10335305
      sha256: "44d10872aff2dc92eb750c899c1aab5bbd5b571b51fbb126527297077d5a1dbb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nbi_vam_2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27230023
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_nbi_vam_2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 2049091
      sha256: "0515706d72725ad883fe40aa69d0abb8cd7c5b51568c08e5f1e061678d726e08"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nbi_vam_2012/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nbi_vam_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nbi_vam_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644827, -22.906568, -57.454433, -9.669633]
---

# Indicadores Sociales (VAM-NBI)_ 2012

El mapa muestra los indicadores sociales de Pobreza, Necesidades Básicas Insatisfechas y Vulnerabilidad a la Seguridad Alimentaria a nivel municipal. Elaborado en base a datos del Censo 2012 por GeoBolivia con datos proporcionados por la Unidad de Análisis de Políticas Sociales y Económicas (UDAPE) y el Programa Mundial de Alimentos (PMA-ONU).

## Ficha técnica

- **Capa original:** `geonode:nbi_vam_2012`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_nbi_vam_2012`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nbi_vam_2012)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 344
- **Extensión WGS84:** `[-69.644827, -22.906568, -57.454433, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nbi_vam_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_nbi_vam_2012) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_nbi_vam_2012`).
[^metadata]: Metadatos de geonode:nbi_vam_2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nbi_vam_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_nbi_vam_2012/datapackage.json`).
