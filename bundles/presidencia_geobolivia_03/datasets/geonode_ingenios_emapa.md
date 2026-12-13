---
type: "Dataset"
title: "Localización de Ingenios EMAPA, 2017"
description: "El mapa muestra los ingenios con los que coordina y trabaja la Empresa de Apoyo a la Producción de Alimentos (EMAPA) en el territorio nacional. Elaborado por EMAPA y actualizado a marzo del 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingenios_emapa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ingenios_emapa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingenios_emapa/metadata.json"
    title: "Metadatos de geonode:ingenios_emapa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingenios_emapa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Ingenios EMAPA, 2017"
    alt_label:
      - "geonode:ingenios_emapa"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ingenios_emapa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingenios_emapa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4229
      sha256: "f1161a414be2141515a75ae1a19a854780705f4d7441ea1a12e2d84d93ff8411"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingenios_emapa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6224
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ingenios_emapa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18749
      sha256: "df68a1aa86667cb1c1186ae97664a2b080d3cbc19d0b0ce0c09a1152406c7cad"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingenios_emapa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingenios_emapa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingenios_emapa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.872039, -17.405214, -63.247005, -14.824447]
---

# Localización de Ingenios EMAPA, 2017

El mapa muestra los ingenios  con los que coordina y trabaja la Empresa de Apoyo a la Producción de Alimentos  (EMAPA)  en el territorio nacional. Elaborado por EMAPA y actualizado a marzo del 2017.

## Ficha técnica

- **Capa original:** `geonode:ingenios_emapa`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ingenios_emapa`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingenios_emapa)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-64.872039, -17.405214, -63.247005, -14.824447]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingenios_emapa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ingenios_emapa) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ingenios_emapa`).
[^metadata]: Metadatos de geonode:ingenios_emapa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingenios_emapa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ingenios_emapa/datapackage.json`).
