---
type: "Dataset"
title: "Cuencas de accesibilidad de las ciudades de La Paz y El Alto_ 2010"
description: "Este mapa representa las cuencas basadas en las barreras físicas, la red vial, los servicios, y accesibilidad a las zonas de la ciudad de La Paz. En el caso de la ciudad de El Alto, se realizó una unión de los documentos: “Accesibilidad estimada según la vulnerabilidad acumulada de las vías esencia…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuencas_accesibilidad_lpea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cuencas_accesibilidad_lpea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas_accesibilidad_lpea/metadata.json"
    title: "Metadatos de geonode:cuencas_accesibilidad_lpea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas_accesibilidad_lpea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuencas de accesibilidad de las ciudades de La Paz y El Alto_ 2010"
    alt_label:
      - "geonode:cuencas_accesibilidad_lpea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_cuencas_accesibilidad_lpea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuencas_accesibilidad_lpea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 62466
      sha256: "a366f0e19fe13a07fef7da231a9cf96790f962b1b2382bfd14cf750aab36b0f2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuencas_accesibilidad_lpea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 140689
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_cuencas_accesibilidad_lpea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 60303
      sha256: "2542343708b2c255026a5bbc4575e6ee73737177aca47822fced321b3e263693"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas_accesibilidad_lpea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas_accesibilidad_lpea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas_accesibilidad_lpea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.311914, -16.699514, -68.005729, -16.436719]
---

# Cuencas de accesibilidad de las ciudades de La Paz y El Alto_ 2010

Este mapa representa las cuencas basadas en las barreras físicas, la red vial, los servicios, y accesibilidad a las zonas de la ciudad de La Paz. En el caso de la ciudad de El Alto, se realizó una unión de los documentos: “Accesibilidad estimada según la vulnerabilidad acumulada de las vías esenciales (Fragilidad del sistema mas factores de compensación)” del investigador Javier Núñez y del shape Acces_Reducida, correspondiente a los distritos 5 y 6 de la ciudad de El Alto. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2010.

## Ficha técnica

- **Capa original:** `geonode:cuencas_accesibilidad_lpea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_cuencas_accesibilidad_lpea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuencas_accesibilidad_lpea)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 36
- **Extensión WGS84:** `[-68.311914, -16.699514, -68.005729, -16.436719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas_accesibilidad_lpea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_cuencas_accesibilidad_lpea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_cuencas_accesibilidad_lpea`).
[^metadata]: Metadatos de geonode:cuencas_accesibilidad_lpea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas_accesibilidad_lpea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_cuencas_accesibilidad_lpea/datapackage.json`).
