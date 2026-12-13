---
type: "Dataset"
title: "Municipios afectados MDEF 05/02/2019"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_05022019_f821b658"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_05022019_f821b658)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_05022019_f821b658/metadata.json"
    title: "Metadatos de geonode:municipios_afectados_mdef_05022019_f821b658 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_05022019_f821b658/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios afectados MDEF 05/02/2019"
    alt_label:
      - "geonode:municipios_afectados_mdef_05022019_f821b658"
      - "geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_05022019_f821b658"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_05022019_f821b658/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1021364
      sha256: "857f6e2e575a9d3f699aab493053b203e76857da2f47a24385fa29d371dd818a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_05022019_f821b658/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2342634
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_05022019_f821b658/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 112945
      sha256: "2d3b4903f926e8cc4f7c344965f1c5b00c2928f1bd136f5186164522859f3573"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_05022019_f821b658/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_05022019_f821b658/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_05022019_f821b658/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.188898, -22.882762, -62.973807, -13.949214]
---

# Municipios afectados MDEF 05/02/2019

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:municipios_afectados_mdef_05022019_f821b658`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_05022019_f821b658`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_05022019_f821b658)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 28
- **Extensión WGS84:** `[-68.188898, -22.882762, -62.973807, -13.949214]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_05022019_f821b658/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_05022019_f821b658) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_municipios_afectados_mdef_05022019_f821b658`).
[^metadata]: Metadatos de geonode:municipios_afectados_mdef_05022019_f821b658 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_05022019_f821b658/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_municipios_afectados_mdef_05022019_f821b658/datapackage.json`).
