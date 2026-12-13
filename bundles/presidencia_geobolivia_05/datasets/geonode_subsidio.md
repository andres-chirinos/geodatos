---
type: "Dataset"
title: "Puntos de distribución del Subsidio Prenatal Universal en Bolivia, 2015"
description: "El mapa presenta la ubicación de 42 puntos de distribución habilitados para la entrega del Subsidio Prenatal Universal por la vida, beneficio social para mujeres embarazas a partir del quinto mes de gestación en 42 centros de entrega. Elaborado por GeoBolivia en base a datos del Ministerio de Desar…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subsidio"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_subsidio)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subsidio/metadata.json"
    title: "Metadatos de geonode:subsidio en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subsidio/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puntos de distribución del Subsidio Prenatal Universal en Bolivia, 2015"
    alt_label:
      - "geonode:subsidio"
      - "geodatosbolivia_presidencia_geobolivia_geonode_subsidio"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subsidio/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3871
      sha256: "587333ff976c75570774672354424e4e9197c3b478bf10f9894e8c0d19d5bd77"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subsidio/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7711
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_subsidio/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20045
      sha256: "516c311aec6c521e9cb25a415700e1d770c48a627b787248de4da4bf4953e715"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subsidio/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subsidio/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subsidio/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.770553, -22.091576, -59.755984, -10.995095]
---

# Puntos de distribución del Subsidio Prenatal Universal en Bolivia, 2015

El mapa presenta la ubicación de 42 puntos de distribución habilitados para la entrega del Subsidio Prenatal Universal por la vida, beneficio social para mujeres embarazas a partir del quinto mes de gestación  en 42 centros de entrega. Elaborado por GeoBolivia en base a datos del Ministerio de Desarrollo Productivo con datos actualizados a octubre de 2015.

## Ficha técnica

- **Capa original:** `geonode:subsidio`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_subsidio`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subsidio)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 39
- **Extensión WGS84:** `[-68.770553, -22.091576, -59.755984, -10.995095]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subsidio/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_subsidio) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_subsidio`).
[^metadata]: Metadatos de geonode:subsidio en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subsidio/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_subsidio/datapackage.json`).
