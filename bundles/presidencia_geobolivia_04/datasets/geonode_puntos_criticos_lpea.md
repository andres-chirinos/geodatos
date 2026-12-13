---
type: "Dataset"
title: "Puntos críticos de acumulación de basura en las ciudades de La Paz y El Alto_ 2011"
description: "Este mapa representa la ubicación geográfica e información de puntos de acumulación de basura en altas cantidades sin recolección. Es importante el desarrollo de proyectos relacionados con el mejoramiento de la calidad de vida de estas zonas, a partir de estrategias tendientes a la detección, evalu…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puntos_criticos_lpea"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puntos_criticos_lpea)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_criticos_lpea/metadata.json"
    title: "Metadatos de geonode:puntos_criticos_lpea en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_criticos_lpea/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puntos críticos de acumulación de basura en las ciudades de La Paz y El Alto_ 2011"
    alt_label:
      - "geonode:puntos_criticos_lpea"
      - "geodatosbolivia_presidencia_geobolivia_geonode_puntos_criticos_lpea"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puntos_criticos_lpea/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13488
      sha256: "61651894b6624fcc42b3a291a81c7c70e7fa8865ec53a685fb8f299253bc646c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puntos_criticos_lpea/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 63247
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_puntos_criticos_lpea/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27124
      sha256: "3dc9f5b967c118c78ac5371249fde8971a9e93b3cdeeafca9c88015263a6f8ca"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_criticos_lpea/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_criticos_lpea/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_criticos_lpea/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.276089, -16.593431, -68.077359, -16.450801]
---

# Puntos críticos de acumulación de basura en las ciudades de La Paz y El Alto_ 2011

Este mapa representa la ubicación geográfica e información de puntos de acumulación de basura en altas cantidades sin recolección. Es importante el desarrollo de proyectos relacionados con el mejoramiento de la calidad de vida de estas zonas, a partir de estrategias tendientes a la detección, evaluación y mitigación de los impactos producidos por diversas actividades en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011

## Ficha técnica

- **Capa original:** `geonode:puntos_criticos_lpea`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_puntos_criticos_lpea`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puntos_criticos_lpea)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 170
- **Extensión WGS84:** `[-68.276089, -16.593431, -68.077359, -16.450801]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_criticos_lpea/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_puntos_criticos_lpea) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_puntos_criticos_lpea`).
[^metadata]: Metadatos de geonode:puntos_criticos_lpea en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_criticos_lpea/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_puntos_criticos_lpea/datapackage.json`).
