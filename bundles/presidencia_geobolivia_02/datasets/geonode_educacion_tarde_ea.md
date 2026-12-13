---
type: "Dataset"
title: "Establecimientos de educación turno tarde en las ciudades de La Paz y El Alto_ 2011"
description: "Este mapa representa la distribución espacial e información sobre las unidades educativas que trabajan en el turno tarde, siendo una de las variables que refleja el comportamiento de la familia en relación a la educación como comportamiento social, cultual y económico. Elaborado por el Programa And…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_educacion_tarde_ea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_educacion_tarde_ea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_educacion_tarde_ea/metadata.json"
    title: "Metadatos de geonode:educacion_tarde_ea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_educacion_tarde_ea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos de educación turno tarde en las ciudades de La Paz y El Alto_ 2011"
    alt_label:
      - "geonode:educacion_tarde_ea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_educacion_tarde_ea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_educacion_tarde_ea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2797
      sha256: "c8703b88b6fcabebe5cc79442ee12218985ebb3af4d455f71db633683c1387b0"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_educacion_tarde_ea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4881
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_educacion_tarde_ea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18149
      sha256: "36370f2f4a45a8736c2ab6a393739f68c877e6ad18955bd67b12eb8a9c00e341"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_educacion_tarde_ea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_educacion_tarde_ea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_educacion_tarde_ea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.210371, -16.584659, -68.148924, -16.499188]
---

# Establecimientos de educación turno tarde en las ciudades de La Paz y El Alto_ 2011

Este mapa representa la distribución espacial e información sobre las unidades educativas que trabajan en el turno tarde, siendo una de las variables que refleja el comportamiento de la familia en relación a la educación como comportamiento social, cultual y económico. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:educacion_tarde_ea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_educacion_tarde_ea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_educacion_tarde_ea)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-68.210371, -16.584659, -68.148924, -16.499188]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_educacion_tarde_ea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_educacion_tarde_ea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_educacion_tarde_ea`).
[^metadata]: Metadatos de geonode:educacion_tarde_ea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_educacion_tarde_ea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_educacion_tarde_ea/datapackage.json`).
