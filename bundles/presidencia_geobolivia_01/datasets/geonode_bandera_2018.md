---
type: "Dataset"
title: "Bandera de la Reinvidicación Marítima, 10 de Marzo 2018"
description: "El mapa muestra el tramo oficial de la bandera más larga del mundo de la reivindicación marítima, desplegada este 10 de marzo en la carretera troncal La Paz y Oruro, que cubre una distancia de 120 Kilómetros, se extenderá desde el casco minero de la ciudad de Oruro hasta la localidad de Calamarca d…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bandera_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bandera_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bandera_2018/metadata.json"
    title: "Metadatos de geonode:bandera_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bandera_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Bandera de la Reinvidicación Marítima, 10 de Marzo 2018"
    alt_label:
      - "geonode:bandera_2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_bandera_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bandera_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 38551
      sha256: "377d8428644da44f159a5b92dd41777cf768f62de04cf1dae7f4364a2b4c297d"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bandera_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 69979
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_bandera_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26015
      sha256: "14922dcd7ceca99619501d534c157a2f20abdde5571a2bc07e7f701c420ca24e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bandera_2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bandera_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bandera_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.123978, -17.926933, -67.118526, -16.900034]
---

# Bandera de la Reinvidicación Marítima, 10 de Marzo 2018

El mapa muestra el tramo oficial de la bandera más larga del mundo de la reivindicación marítima, desplegada este 10 de marzo en la carretera troncal La Paz y Oruro,  que cubre una distancia de 120 Kilómetros, se extenderá desde el casco minero de la ciudad de Oruro hasta la localidad de Calamarca del departamento de La Paz, las localidades que unirá son: Caracollo, Kemalla, Vila Vila, Panduro, Konani, Belén, Sica sica, Patacamaya, Viscachani, Ayo Ayo y Calamarca. Muchas instituciones públicas, privadas y sociedad civil contribuyeron para la confección de la bandera marítima.

## Ficha técnica

- **Capa original:** `geonode:bandera_2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_bandera_2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bandera_2018)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-68.123978, -17.926933, -67.118526, -16.900034]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bandera_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_bandera_2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_bandera_2018`).
[^metadata]: Metadatos de geonode:bandera_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bandera_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_bandera_2018/datapackage.json`).
