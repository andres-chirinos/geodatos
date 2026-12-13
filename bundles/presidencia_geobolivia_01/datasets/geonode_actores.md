---
type: "Dataset"
title: "Actores institucionales en las ciudades de La Paz y El Alto_ 2011"
description: "Este mapa representa la distribución espacial de los establecimientos principales en casos de emergencia, entidades como Gobiernos municipales, fuerzas armadas, bomberos policias, etc. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - B…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_actores"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_actores)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_actores/metadata.json"
    title: "Metadatos de geonode:actores en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_actores/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Actores institucionales en las ciudades de La Paz y El Alto_ 2011"
    alt_label:
      - "geonode:actores"
      - "geodatosbolivia_presidencia_geobolivia_geonode_actores"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_actores/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10992
      sha256: "c7b3decf3267d7ac0ea02db51d5933dda53ec4cd0ede466a08c1276c336a6fb7"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_actores/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34121
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_actores/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23656
      sha256: "863f156438dd2f0c4f9ea384f30bf2c2041edc2aea5861be51e23153f2aaff5f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_actores/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_actores/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_actores/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.199841, -16.543125, -68.057825, -16.472127]
---

# Actores institucionales en las ciudades de La Paz y El Alto_ 2011

Este mapa representa la distribución espacial de los establecimientos principales en casos de emergencia, entidades como Gobiernos municipales, fuerzas armadas, bomberos policias, etc. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:actores`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_actores`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_actores)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 118
- **Extensión WGS84:** `[-68.199841, -16.543125, -68.057825, -16.472127]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_actores/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_actores) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_actores`).
[^metadata]: Metadatos de geonode:actores en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_actores/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_actores/datapackage.json`).
