---
type: "Dataset"
title: "Puntos críticos de acumulación de basura en las ciudades de La Paz y El Alto (2011)"
description: "Ubicación geográfica e información de puntos de acumulación de basura en altas cantidades sin recolección. Es importante el desarrollo de proyectos relacionados con el mejoramiento de la calidad de vida de estas zonas, a partir de estrategias tendientes a la detección, evaluación y mitigación de lo…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puntos_criticos_lpea_7e34cfca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puntos_criticos_lpea_7e34cfca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_criticos_lpea_7e34cfca/metadata.json"
    title: "Metadatos de geonode:puntos_criticos_lpea_7e34cfca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_criticos_lpea_7e34cfca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Puntos críticos de acumulación de basura en las ciudades de La Paz y El Alto (2011)"
    alt_label:
      - "geonode:puntos_criticos_lpea_7e34cfca"
      - "geodatosbolivia_planificacion_geobolivia_geonode_puntos_criticos_lpea_7e34cfca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puntos_criticos_lpea_7e34cfca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12557
      sha256: "3d37ea05261245986c7551dbca4b3c71253a9b0456d3fc7a648c76234212537f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puntos_criticos_lpea_7e34cfca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 65689
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_puntos_criticos_lpea_7e34cfca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27124
      sha256: "3dc9f5b967c118c78ac5371249fde8971a9e93b3cdeeafca9c88015263a6f8ca"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_criticos_lpea_7e34cfca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_criticos_lpea_7e34cfca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_criticos_lpea_7e34cfca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.276089, -16.593431, -68.077359, -16.450801]
---

# Puntos críticos de acumulación de basura en las ciudades de La Paz y El Alto (2011)

Ubicación geográfica e información de puntos de acumulación de basura en altas cantidades sin recolección. Es importante el desarrollo de proyectos relacionados con el mejoramiento de la calidad de vida de estas zonas, a partir de estrategias tendientes a la detección, evaluación y mitigación de los impactos producidos por diversas actividades en las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de Formación y de Investigación sobre la Vulnerabilidad y los Riesgos Urbanos - Bolivia, Ecuador, Perú - PACIVUR del Instituto de Investigaciones para el Desarrollo (IRD), en el año 2011

## Ficha técnica

- **Capa original:** `geonode:puntos_criticos_lpea_7e34cfca`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_puntos_criticos_lpea_7e34cfca`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puntos_criticos_lpea_7e34cfca)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 170
- **Extensión WGS84:** `[-68.276089, -16.593431, -68.077359, -16.450801]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_criticos_lpea_7e34cfca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_puntos_criticos_lpea_7e34cfca) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_puntos_criticos_lpea_7e34cfca`).
[^metadata]: Metadatos de geonode:puntos_criticos_lpea_7e34cfca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_criticos_lpea_7e34cfca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_puntos_criticos_lpea_7e34cfca/datapackage.json`).
