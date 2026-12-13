---
type: "Dataset"
title: "Mapa de grados de intensidad sismica en la escala de Richter_ Bolivia 2002"
description: "El mapa muestra la intensidad sísmica de los epicentros en cinco categorías y se representan por asteriscos según su intensidad (mayor a menor grado) y la profundidad de acuerdo a la escala de Richter registrados por el observatorio de San Calixto. Elaborado por la Unidad de Ordenamiento Territoria…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sismosregistrados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sismosregistrados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismosregistrados/metadata.json"
    title: "Metadatos de geonode:sismosregistrados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismosregistrados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de grados de intensidad sismica en la escala de Richter_ Bolivia 2002"
    alt_label:
      - "geonode:sismosregistrados"
      - "geodatosbolivia_presidencia_geobolivia_geonode_sismosregistrados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sismosregistrados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3985
      sha256: "c252da26ed9b37293db2fb3be55c5358416bca5f8418655a6108ed42bdc715fb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sismosregistrados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10751
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_sismosregistrados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21394
      sha256: "c575b5bf0575e9f2180967ca2de99c68730c876b60bd888be568c6767c30c1f0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismosregistrados/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismosregistrados/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismosregistrados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.598068, -22.693178, -61.101224, -15.216383]
---

# Mapa de grados de intensidad sismica en la escala de Richter_ Bolivia 2002

El mapa muestra la intensidad sísmica de los epicentros en cinco categorías y se representan por asteriscos según su intensidad (mayor a menor grado) y la profundidad de acuerdo a la escala de Richter registrados por el observatorio de San Calixto. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:sismosregistrados`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_sismosregistrados`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sismosregistrados)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 49
- **Extensión WGS84:** `[-68.598068, -22.693178, -61.101224, -15.216383]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismosregistrados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_sismosregistrados) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_sismosregistrados`).
[^metadata]: Metadatos de geonode:sismosregistrados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismosregistrados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_sismosregistrados/datapackage.json`).
