---
type: "Dataset"
title: "Establecimientos de educación turno tarde en las ciudades de La Paz y El Alto (2011)"
description: "Información geoespacial de la distribución espacial e información sobre las unidades educativas que trabajan en el turno tarde, siendo una de las variables que refleja el comportamiento de la familia en relación a la educación como comportamiento social, cultual y económico. Elaborado por el Progra…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_tarde_ea_4ca5273d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_educacion_tarde_ea_4ca5273d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_tarde_ea_4ca5273d/metadata.json"
    title: "Metadatos de geonode:educacion_tarde_ea_4ca5273d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_tarde_ea_4ca5273d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos de educación turno tarde en las ciudades de La Paz y El Alto (2011)"
    alt_label:
      - "geonode:educacion_tarde_ea_4ca5273d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_educacion_tarde_ea_4ca5273d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_tarde_ea_4ca5273d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2804
      sha256: "0b3f5631080710c565898d352fd958d50cb3a3b5e4cfb667d4a00bae5489c1aa"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_tarde_ea_4ca5273d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5180
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_tarde_ea_4ca5273d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18149
      sha256: "36370f2f4a45a8736c2ab6a393739f68c877e6ad18955bd67b12eb8a9c00e341"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_tarde_ea_4ca5273d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_tarde_ea_4ca5273d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_tarde_ea_4ca5273d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.210371, -16.584659, -68.148924, -16.499188]
---

# Establecimientos de educación turno tarde en las ciudades de La Paz y El Alto (2011)

Información geoespacial de la distribución espacial e información sobre las unidades educativas que trabajan en el turno tarde, siendo una de las variables que refleja el comportamiento de la familia en relación a la educación como comportamiento social, cultual y económico. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:educacion_tarde_ea_4ca5273d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_educacion_tarde_ea_4ca5273d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_tarde_ea_4ca5273d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-68.210371, -16.584659, -68.148924, -16.499188]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_tarde_ea_4ca5273d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_educacion_tarde_ea_4ca5273d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_tarde_ea_4ca5273d`).
[^metadata]: Metadatos de geonode:educacion_tarde_ea_4ca5273d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_tarde_ea_4ca5273d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_tarde_ea_4ca5273d/datapackage.json`).
