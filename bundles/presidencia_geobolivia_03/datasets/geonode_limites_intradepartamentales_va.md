---
type: "Dataset"
title: "Mapa Municipios con Ley de Delimitación Aprobada_ Bolivia 2020"
description: "El mapa muestra los municipios que tienen ley de delimitación aprobada en el territorio nacional, corresponde a los límites intradepartamentales del país. Información proporcionada por el Viceministerio de Autonomías que pertenece al Ministerio de la Presidencia en fecha julio del 2020."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limites_intradepartamentales_va"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_limites_intradepartamentales_va)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_intradepartamentales_va/metadata.json"
    title: "Metadatos de geonode:limites_intradepartamentales_va en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_intradepartamentales_va/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Municipios con Ley de Delimitación Aprobada_ Bolivia 2020"
    alt_label:
      - "geonode:limites_intradepartamentales_va"
      - "geodatosbolivia_presidencia_geobolivia_geonode_limites_intradepartamentales_va"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limites_intradepartamentales_va/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 727010
      sha256: "6832fc424e6444ca244c6ba6fad8fc5bf20f876d245304076d4ed09dad7ee33c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limites_intradepartamentales_va/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1430095
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_limites_intradepartamentales_va/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 80320
      sha256: "1e921edfa289063e15310ef1c3d8ea6db633317e20e7e6e896c8a2a1843e5a93"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_intradepartamentales_va/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_intradepartamentales_va/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_intradepartamentales_va/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.320217, -20.765993, -57.940775, -15.117533]
---

# Mapa Municipios con Ley de Delimitación Aprobada_ Bolivia 2020

El mapa muestra los municipios que tienen ley de delimitación aprobada en el territorio nacional, corresponde a los límites intradepartamentales del país. Información proporcionada por el Viceministerio de Autonomías que pertenece al Ministerio de la Presidencia en fecha julio del 2020.

## Ficha técnica

- **Capa original:** `geonode:limites_intradepartamentales_va`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_limites_intradepartamentales_va`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limites_intradepartamentales_va)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 132
- **Extensión WGS84:** `[-69.320217, -20.765993, -57.940775, -15.117533]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_intradepartamentales_va/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_limites_intradepartamentales_va) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_limites_intradepartamentales_va`).
[^metadata]: Metadatos de geonode:limites_intradepartamentales_va en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_intradepartamentales_va/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_limites_intradepartamentales_va/datapackage.json`).
