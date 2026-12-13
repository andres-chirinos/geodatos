---
type: "Dataset"
title: "Número de eventos por distritos en las ciudades de La Paz y El Alto"
description: "Información geoespacial del número de eventos en los distritos de la ciudad de El Alto y macrodistritos de la ciudad de La Paz, Conteniendo la información únicamente del número de eventos ocurridos desde el año 1970 hasta el 2007. Elaborado por el Programa Andino de Formación y de Investigación sob…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_eventos_por_distritos_c7385dce"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_eventos_por_distritos_c7385dce)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eventos_por_distritos_c7385dce/metadata.json"
    title: "Metadatos de geonode:eventos_por_distritos_c7385dce en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eventos_por_distritos_c7385dce/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Número de eventos por distritos en las ciudades de La Paz y El Alto"
    alt_label:
      - "geonode:eventos_por_distritos_c7385dce"
      - "geodatosbolivia_planificacion_geobolivia_geonode_eventos_por_distritos_c7385dce"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_eventos_por_distritos_c7385dce/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20132
      sha256: "632c12386936c14dd2132a9449f19cc3a2e4b72bd62d098009b428ca9c153c48"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_eventos_por_distritos_c7385dce/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 53229
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_eventos_por_distritos_c7385dce/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 47406
      sha256: "972937f192cacc8a298b8d49a498761f4a11b94b37a5802c798d8f8fdc99ac08"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eventos_por_distritos_c7385dce/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eventos_por_distritos_c7385dce/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eventos_por_distritos_c7385dce/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.304961, -16.634489, -67.623439, -15.766181]
---

# Número de eventos por distritos en las ciudades de La Paz y El Alto

Información geoespacial del número de eventos en los distritos de la ciudad de El Alto y macrodistritos de la ciudad de La Paz, Conteniendo la información únicamente del número de eventos ocurridos desde el año 1970 hasta el 2007. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:eventos_por_distritos_c7385dce`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_eventos_por_distritos_c7385dce`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_eventos_por_distritos_c7385dce)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-68.304961, -16.634489, -67.623439, -15.766181]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eventos_por_distritos_c7385dce/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_eventos_por_distritos_c7385dce) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_eventos_por_distritos_c7385dce`).
[^metadata]: Metadatos de geonode:eventos_por_distritos_c7385dce en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eventos_por_distritos_c7385dce/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_eventos_por_distritos_c7385dce/datapackage.json`).
