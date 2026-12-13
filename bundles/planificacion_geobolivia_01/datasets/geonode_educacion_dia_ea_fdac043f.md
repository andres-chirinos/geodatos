---
type: "Dataset"
title: "Establecimientos de educación turno mañana en las ciudades de La Paz y El Alto (2011)"
description: "Información geoespacial de la distribución espacial e información sobre las unidades educativas que trabajan en el turno mañana, siendo una de las variables que refleja el comportamiento de la familia en relación a la educación como comportamiento social, cultual y económico. Elaborado por el Progr…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_dia_ea_fdac043f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_educacion_dia_ea_fdac043f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_dia_ea_fdac043f/metadata.json"
    title: "Metadatos de geonode:educacion_dia_ea_fdac043f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_dia_ea_fdac043f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Establecimientos de educación turno mañana en las ciudades de La Paz y El Alto (2011)"
    alt_label:
      - "geonode:educacion_dia_ea_fdac043f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_educacion_dia_ea_fdac043f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_dia_ea_fdac043f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4712
      sha256: "ba93f6e96f499dd43d04117829af0ee13eec689ce552156c0cb48635a2498374"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_dia_ea_fdac043f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14961
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_educacion_dia_ea_fdac043f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19738
      sha256: "bcaa196fd3f7ca2dcf5588a531e33b3966e1f3db9934a8941a674e0ffd5237c4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_dia_ea_fdac043f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_dia_ea_fdac043f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_dia_ea_fdac043f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.233947, -16.5588, -68.147002, -16.4794]
---

# Establecimientos de educación turno mañana en las ciudades de La Paz y El Alto (2011)

Información geoespacial de la distribución espacial e información sobre las unidades educativas que trabajan en el turno mañana, siendo una de las variables que refleja el comportamiento de la familia en relación a la educación como comportamiento social, cultual y económico. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:educacion_dia_ea_fdac043f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_educacion_dia_ea_fdac043f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_dia_ea_fdac043f)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 66
- **Extensión WGS84:** `[-68.233947, -16.5588, -68.147002, -16.4794]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_dia_ea_fdac043f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_educacion_dia_ea_fdac043f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_educacion_dia_ea_fdac043f`).
[^metadata]: Metadatos de geonode:educacion_dia_ea_fdac043f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_dia_ea_fdac043f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_educacion_dia_ea_fdac043f/datapackage.json`).
