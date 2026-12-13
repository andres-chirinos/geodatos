---
type: "Dataset"
title: "Localización Proyectos del Programa de Riego con Enfoque de Cuencas (PRONAREC) Bolivia, 2017"
description: "En el mapa se muestra la ubicación de los proyectos de riego del Programa PRONAREC ejecutados a través del FPS. El objetivo fue reducir el impacto de las amenazas fortaleciendo las capacidades productivas , a través del mejoramiento y rehabilitación de sistemas de riego y el manejo integral de cuen…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pronarec_ii"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pronarec_ii)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pronarec_ii/metadata.json"
    title: "Metadatos de geonode:pronarec_ii en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pronarec_ii/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización Proyectos del Programa de Riego con Enfoque de Cuencas (PRONAREC) Bolivia, 2017"
    alt_label:
      - "geonode:pronarec_ii"
      - "geodatosbolivia_presidencia_geobolivia_geonode_pronarec_ii"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pronarec_ii/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9627
      sha256: "d2e9b93a9dc249fe731003fc345651aefa6e2ee99da3fc329b0cb6b3f0313a5a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pronarec_ii/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25714
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_pronarec_ii/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22012
      sha256: "2288d2adb4f9b951e69b9c386a87ee54d21cb6d87ff4fc093b5dd59de96201a0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pronarec_ii/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pronarec_ii/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pronarec_ii/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.03786, -22.684717, -63.104481, -16.6877]
---

# Localización Proyectos del Programa de Riego con Enfoque de Cuencas (PRONAREC) Bolivia, 2017

En el mapa se muestra la ubicación de los proyectos de riego del Programa PRONAREC ejecutados a través del FPS. El objetivo  fue reducir el impacto de las amenazas fortaleciendo las capacidades productivas , a través del mejoramiento y rehabilitación de sistemas de riego y el manejo integral de cuencas para el desarrollo y recuperación de las comunidades afectadas por los desastres.  Incrementar la superficie bajo riego y mejorar la eficiencia del uso del agua y suelo con fines agrícolas.

## Ficha técnica

- **Capa original:** `geonode:pronarec_ii`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_pronarec_ii`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pronarec_ii)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 76
- **Extensión WGS84:** `[-68.03786, -22.684717, -63.104481, -16.6877]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pronarec_ii/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_pronarec_ii) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_pronarec_ii`).
[^metadata]: Metadatos de geonode:pronarec_ii en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pronarec_ii/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_pronarec_ii/datapackage.json`).
