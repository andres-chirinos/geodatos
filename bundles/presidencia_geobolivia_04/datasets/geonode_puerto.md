---
type: "Dataset"
title: "Mapa de Puertos Sudamérica COSIPLAN_ 2015."
description: "Puntos que representan la ubicación geográfica de puertos marítimos y fluviales. Incluye información acerca de: nombre, Uso/función, necesidad de dragado, condición operacional, propiedad de la infraestructura entre otras."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puerto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puerto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puerto/metadata.json"
    title: "Metadatos de geonode:puerto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puerto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Puertos Sudamérica COSIPLAN_ 2015."
    alt_label:
      - "geonode:puerto"
      - "geodatosbolivia_presidencia_geobolivia_geonode_puerto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puerto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 57609
      sha256: "129ab3716939371103aa23cc35fb3fa9519760873855ee5b266cded197c53e23"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puerto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 390516
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puerto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 58205
      sha256: "5bd3ce2eafb20dff2657a64aa3c1229b3d0af5367d808d6d4ee6e76ded2e9d1a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puerto/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puerto/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puerto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-81.281772, -54.816667, -32.411, 11.942876]
---

# Mapa de Puertos Sudamérica COSIPLAN_ 2015.

Puntos que representan la ubicación geográfica de puertos marítimos y fluviales. Incluye información acerca de: nombre, Uso/función, necesidad de dragado, condición operacional, propiedad de la infraestructura entre otras.

## Ficha técnica

- **Capa original:** `geonode:puerto`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_puerto`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puerto)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 851
- **Extensión WGS84:** `[-81.281772, -54.816667, -32.411, 11.942876]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puerto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puerto) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puerto`).
[^metadata]: Metadatos de geonode:puerto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puerto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puerto/datapackage.json`).
