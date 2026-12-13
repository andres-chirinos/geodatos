---
type: "Dataset"
title: "Departamentos afectados MDEF 19/02/2019"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_19022019_74d45396"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_19022019_74d45396)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_afectados_mdef_19022019_74d45396/metadata.json"
    title: "Metadatos de geonode:departamentos_afectados_mdef_19022019_74d45396 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_afectados_mdef_19022019_74d45396/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Departamentos afectados MDEF 19/02/2019"
    alt_label:
      - "geonode:departamentos_afectados_mdef_19022019_74d45396"
      - "geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_19022019_74d45396"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_19022019_74d45396/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1759626
      sha256: "e2e8b4f0d16ff0b93a00a0b9854018aedc9ea66fee9d078ef41ce10f9a8fd1cc"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_19022019_74d45396/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4919159
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_19022019_74d45396/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 194820
      sha256: "5b96bb5e0aea0878ca9dc883230982fe309d363b309ebc0f1c1a519e99af636a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_afectados_mdef_19022019_74d45396/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_afectados_mdef_19022019_74d45396/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_afectados_mdef_19022019_74d45396/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645246, -22.906568, -57.454434, -9.669633]
---

# Departamentos afectados MDEF 19/02/2019

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:departamentos_afectados_mdef_19022019_74d45396`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_19022019_74d45396`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_19022019_74d45396)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.645246, -22.906568, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_afectados_mdef_19022019_74d45396/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_19022019_74d45396) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_departamentos_afectados_mdef_19022019_74d45396`).
[^metadata]: Metadatos de geonode:departamentos_afectados_mdef_19022019_74d45396 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_afectados_mdef_19022019_74d45396/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_departamentos_afectados_mdef_19022019_74d45396/datapackage.json`).
