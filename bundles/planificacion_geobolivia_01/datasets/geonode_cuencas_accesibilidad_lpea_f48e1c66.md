---
type: "Dataset"
title: "Cuencas de accesibilidad de las ciudades de La Paz y El Alto (2010)"
description: "Información geoespacial de las cuencas basadas en las barreras físicas, la red vial, los servicios, y accesibilidad a las zonas de la ciudad de La Paz. En el caso de la ciudad de El Alto, se realizó una unión de los documentos: “Accesibilidad estimada según la vulnerabilidad acumulada de las vías e…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuencas_accesibilidad_lpea_f48e1c66"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cuencas_accesibilidad_lpea_f48e1c66)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencas_accesibilidad_lpea_f48e1c66/metadata.json"
    title: "Metadatos de geonode:cuencas_accesibilidad_lpea_f48e1c66 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencas_accesibilidad_lpea_f48e1c66/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas de accesibilidad de las ciudades de La Paz y El Alto (2010)"
    alt_label:
      - "geonode:cuencas_accesibilidad_lpea_f48e1c66"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cuencas_accesibilidad_lpea_f48e1c66"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuencas_accesibilidad_lpea_f48e1c66/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 51540
      sha256: "462fa3d4bec42289759800a25fc91b82ec442c0b292786fe27fc8e99d54cbb1c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuencas_accesibilidad_lpea_f48e1c66/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 141184
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cuencas_accesibilidad_lpea_f48e1c66/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 60303
      sha256: "2542343708b2c255026a5bbc4575e6ee73737177aca47822fced321b3e263693"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencas_accesibilidad_lpea_f48e1c66/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencas_accesibilidad_lpea_f48e1c66/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencas_accesibilidad_lpea_f48e1c66/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.311914, -16.699514, -68.005729, -16.436719]
---

# Cuencas de accesibilidad de las ciudades de La Paz y El Alto (2010)

Información geoespacial de las cuencas basadas en las barreras físicas, la red vial, los servicios, y accesibilidad a las zonas de la ciudad de La Paz. En el caso de la ciudad de El Alto, se realizó una unión de los documentos: “Accesibilidad estimada según la vulnerabilidad acumulada de las vías esenciales (Fragilidad del sistema mas factores de compensación)” del investigador Javier Núñez y del shape Acces_Reducida, correspondiente a los distritos 5 y 6 de la ciudad de El Alto. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2010.

## Ficha técnica

- **Capa original:** `geonode:cuencas_accesibilidad_lpea_f48e1c66`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cuencas_accesibilidad_lpea_f48e1c66`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuencas_accesibilidad_lpea_f48e1c66)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-68.311914, -16.699514, -68.005729, -16.436719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencas_accesibilidad_lpea_f48e1c66/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cuencas_accesibilidad_lpea_f48e1c66) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cuencas_accesibilidad_lpea_f48e1c66`).
[^metadata]: Metadatos de geonode:cuencas_accesibilidad_lpea_f48e1c66 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencas_accesibilidad_lpea_f48e1c66/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cuencas_accesibilidad_lpea_f48e1c66/datapackage.json`).
