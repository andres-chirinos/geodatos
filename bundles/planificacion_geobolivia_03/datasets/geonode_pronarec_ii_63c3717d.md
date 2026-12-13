---
type: "Dataset"
title: "Localización Proyectos del Programa de Riego con Enfoque de Cuencas (PRONAREC) Bolivia (2017)"
description: "Ubicación de los proyectos de riego del Programa PRONAREC ejecutados a través del FPS. El objetivo fue reducir el impacto de las amenazas fortaleciendo las capacidades productivas , a través del mejoramiento y rehabilitación de sistemas de riego y el manejo integral de cuencas para el desarrollo y…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pronarec_ii_63c3717d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pronarec_ii_63c3717d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pronarec_ii_63c3717d/metadata.json"
    title: "Metadatos de geonode:pronarec_ii_63c3717d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pronarec_ii_63c3717d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización Proyectos del Programa de Riego con Enfoque de Cuencas (PRONAREC) Bolivia (2017)"
    alt_label:
      - "geonode:pronarec_ii_63c3717d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_pronarec_ii_63c3717d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pronarec_ii_63c3717d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9736
      sha256: "e3c93fd11bfe158aa3a70bcf1beee72899c0e575565106193c6afac64692340d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pronarec_ii_63c3717d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 26693
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pronarec_ii_63c3717d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22012
      sha256: "2288d2adb4f9b951e69b9c386a87ee54d21cb6d87ff4fc093b5dd59de96201a0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pronarec_ii_63c3717d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pronarec_ii_63c3717d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pronarec_ii_63c3717d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.03786, -22.684717, -63.104481, -16.6877]
---

# Localización Proyectos del Programa de Riego con Enfoque de Cuencas (PRONAREC) Bolivia (2017)

Ubicación de los proyectos de riego del Programa PRONAREC ejecutados a través del FPS. El objetivo fue reducir el impacto de las amenazas fortaleciendo las capacidades productivas , a través del mejoramiento y rehabilitación de sistemas de riego y el manejo integral de cuencas para el desarrollo y recuperación de las comunidades afectadas por los desastres. Incrementar la superficie bajo riego y mejorar la eficiencia del uso del agua y suelo con fines agrícolas.

## Ficha técnica

- **Capa original:** `geonode:pronarec_ii_63c3717d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_pronarec_ii_63c3717d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pronarec_ii_63c3717d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 76
- **Extensión WGS84:** `[-68.03786, -22.684717, -63.104481, -16.6877]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pronarec_ii_63c3717d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pronarec_ii_63c3717d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pronarec_ii_63c3717d`).
[^metadata]: Metadatos de geonode:pronarec_ii_63c3717d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pronarec_ii_63c3717d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pronarec_ii_63c3717d/datapackage.json`).
