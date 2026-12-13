---
type: "Dataset"
title: "Representatividad de Unidades Ecológicas"
description: "Cobertura de la Representación de unidades ecológicas (15% de cada unidad ecológica con mayores valores de riqueza de endemismo). Información extraida de la publicación de las Prioridades de Conservación de la Biodiversidad de Bolivia. Elaborada por el SERNAP, FAN, TROPICO, CEP, NORDECO, GEF II, CI…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_6_representatividad_unidades_ecologicas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_6_representatividad_unidades_ecologicas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_6_representatividad_unidades_ecologicas/metadata.json"
    title: "Metadatos de geonode:6_representatividad_unidades_ecologicas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_6_representatividad_unidades_ecologicas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Representatividad de Unidades Ecológicas"
    alt_label:
      - "geonode:6_representatividad_unidades_ecologicas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_6_representatividad_unidades_ecologicas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_6_representatividad_unidades_ecologicas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 223289
      sha256: "eec007b7f8403efeb20d19bdd6f75b16298a81c70aaa2ebce554f68cc4eb1c6f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_6_representatividad_unidades_ecologicas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 575423
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_6_representatividad_unidades_ecologicas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 155332
      sha256: "3d1a06e047604e3d0e6819fa7d21e44f3f257be54b8f57a7b2a9e344f37dfa06"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_6_representatividad_unidades_ecologicas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_6_representatividad_unidades_ecologicas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_6_representatividad_unidades_ecologicas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.436678, -22.885165, -57.931649, -9.695473]
---

# Representatividad de Unidades Ecológicas

Cobertura de la Representación de unidades ecológicas (15% de cada unidad ecológica con mayores valores de riqueza de endemismo). Información extraida de la publicación de las Prioridades de Conservación de la Biodiversidad de Bolivia. Elaborada por el SERNAP, FAN, TROPICO, CEP, NORDECO, GEF II, CI, TNC, WCS, Universidad de Eberswalde. Editorial FAN, Santa Cruz, Bolivia.

## Ficha técnica

- **Capa original:** `geonode:6_representatividad_unidades_ecologicas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_6_representatividad_unidades_ecologicas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_6_representatividad_unidades_ecologicas)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 764
- **Extensión WGS84:** `[-69.436678, -22.885165, -57.931649, -9.695473]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_6_representatividad_unidades_ecologicas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_6_representatividad_unidades_ecologicas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_6_representatividad_unidades_ecologicas`).
[^metadata]: Metadatos de geonode:6_representatividad_unidades_ecologicas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_6_representatividad_unidades_ecologicas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_6_representatividad_unidades_ecologicas/datapackage.json`).
