---
type: "Dataset"
title: "Recorrido de los carros recolectores de desechos sólidos en las ciudades de La Paz y El Alto (2011)"
description: "Ubicación geográfica e información de los puntos que indican el inicio y el final de los recorridos que realizan los carros recolectores de basura en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bo…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puntos_fi_lpea_799009b9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puntos_fi_lpea_799009b9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_fi_lpea_799009b9/metadata.json"
    title: "Metadatos de geonode:puntos_fi_lpea_799009b9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_fi_lpea_799009b9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Recorrido de los carros recolectores de desechos sólidos en las ciudades de La Paz y El Alto (2011)"
    alt_label:
      - "geonode:puntos_fi_lpea_799009b9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_puntos_fi_lpea_799009b9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puntos_fi_lpea_799009b9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17137
      sha256: "da31be048c3fd82ac1da6875739c88fdba79c53674239264779df06228216fb1"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puntos_fi_lpea_799009b9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 95656
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puntos_fi_lpea_799009b9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31980
      sha256: "710dd5943874e437e41393e52dcdbe8565db89b9037d58b143dae7ddc2c1e8fc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_fi_lpea_799009b9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_fi_lpea_799009b9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_fi_lpea_799009b9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.25105, -16.619334, -68.029423, -16.443191]
---

# Recorrido de los carros recolectores de desechos sólidos en las ciudades de La Paz y El Alto (2011)

Ubicación geográfica e información de los puntos que indican el inicio y el final de los recorridos que realizan los carros recolectores de basura en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:puntos_fi_lpea_799009b9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_puntos_fi_lpea_799009b9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puntos_fi_lpea_799009b9)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 353
- **Extensión WGS84:** `[-68.25105, -16.619334, -68.029423, -16.443191]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_fi_lpea_799009b9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puntos_fi_lpea_799009b9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puntos_fi_lpea_799009b9`).
[^metadata]: Metadatos de geonode:puntos_fi_lpea_799009b9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_fi_lpea_799009b9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_fi_lpea_799009b9/datapackage.json`).
